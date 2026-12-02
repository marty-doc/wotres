# items.components.shared_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.shared_components
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:10

## Objects

### items.components.shared_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/shared_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 112, 
  "attribute_names": [
    "ALLOWED_STATIC_ATTRS", 
    "AccuracyStacksParams", 
    "AttachmentSize", 
    "AttachmentSlotDescription", 
    "AutoreloaderSurgeParams", 
    "AuxiliaryRocketLauncherParams", 
    "BattleFuryParams", 
    "BustleFeedParams", 
    "Camouflage", 
    "ChargeShotParams", 
    "ChargeableBurstParams", 
    "ConcentrationModeParams", 
    "CrestMovingParams", 
    "CustomizationSlotDescription", 
    "DEBUFFS_TYPES", 
    "DEFAULT_CAMOUFLAGE", 
    "DEFAULT_DEVICE_HEALTH", 
    "DEFAULT_MATERIAL_INFO", 
    "DebuffsParams", 
    "DeviceHealth", 
    "EMPTY_CAMOUFLAGE", 
    "EmblemSlot", 
    "ExtraShotClipParams", 
    "GunMechanicsParams", 
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunParams", 
    "I18nComponent", 
    "I18nExposedComponent", 
    "I18nString", 
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_WEB", 
    "ITEM_TYPES", 
    "ImprovedRammingParams", 
    "ImpulseData", 
    "KMH_TO_MS", 
    "LOG_WARNING", 
    "LodSettings", 
    "LowChargeShotParams", 
    "MECHANIC_NAME_TO_IDX", 
    "MaterialInfo", 
    "MechanicsParams", 
    "MiscSlot", 
    "ModelStatesPaths", 
    "NodesAndGroups", 
    "ObjectSlot", 
    "OverheatGunParams", 
    "OverheatStacksParams", 
    "PillboxSiegeModeParams", 
    "PowerModeParams", 
    "ProjectionDecalSlotDescription", 
    "PropellantGunDamageFactors", 
    "PropellantGunParams", 
    "PropellantGunStage", 
    "RechargeableNitroParams", 
    "ReflectionMetaclass", 
    "RocketAccelerationParams", 
    "SIGHT_POINTER_COMMON_CONSTANTS", 
    "SecondaryGunParams", 
    "ShellCalibrationBonus", 
    "ShellCalibrationParams", 
    "ShellSwitcherParams", 
    "SightPointerAbilityStage", 
    "SightPointerParams", 
    "SoftException", 
    "SpecBoostModeParams", 
    "SpeedTriggerData", 
    "StagedJetBoostersParams", 
    "StanceDanceParams", 
    "StationaryReloadParams", 
    "SupportWeaponParams", 
    "SwingingSettings", 
    "TargetDesignatorParams", 
    "TemperatureGunParams", 
    "TemperatureGunThermalState", 
    "TemperatureGunThermalStates", 
    "TickedImpulseData", 
    "VehicleMechanic", 
    "WheeledDashParams", 
    "_I18nConvertedFlags", 
    "_xml", 
    "absolute_import", 
    "addMechanicsParamsAttrs", 
    "c11n_constants", 
    "component_constants", 
    "division", 
    "i18n", 
    "isclose", 
    "lmap", 
    "lzip", 
    "namedtuple", 
    "partial", 
    "path_builder", 
    "pickle", 
    "radians", 
    "readImpulseData", 
    "readMechanicVariant", 
    "readShellCDsByName", 
    "readTickedImpulseData", 
    "reflectedNamedTuple", 
    "typing", 
    "viewitems", 
    "with_metaclass", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.AccuracyStacksParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "aimBonusCap", 
    "aimLevelBonus", 
    "gainMaxSpd", 
    "gainTime", 
    "getDefaultMechanicsMiscAttributes", 
    "levelAfterShot", 
    "levelInitial", 
    "levelMax", 
    "stabilizeBonus"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.shared_components.AccuracyStacksParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AccuracyStacksParams"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.shared_components.AccuracyStacksParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AccuracyStacksParams"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.shared_components.AccuracyStacksParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AccuracyStacksParams"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.AttachmentSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.AttachmentSlotDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "applyType", 
    "attachNode", 
    "compatibleModels", 
    "enableVisTunnel", 
    "hangerId", 
    "hangerRotation", 
    "hiddenForUser", 
    "position", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "size", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.AttachmentSlotDescription.scaleFactorId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.AttachmentSlotDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.AutoreloaderSurgeParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_MAX_CHARGES", 
    "_MIN_CHARGES", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "chargeTimeSFullClip", 
    "chargeTimeSRegular", 
    "getDefaultMechanicsMiscAttributes", 
    "maxCharges", 
    "reloadTime", 
    "startCharges"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### items.components.shared_components.AutoreloaderSurgeParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AutoreloaderSurgeParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### items.components.shared_components.AutoreloaderSurgeParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AutoreloaderSurgeParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### items.components.shared_components.AutoreloaderSurgeParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AutoreloaderSurgeParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.AuxiliaryRocketLauncherParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "isActiveMechanics"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.AuxiliaryRocketLauncherParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AuxiliaryRocketLauncherParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.AuxiliaryRocketLauncherParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.AuxiliaryRocketLauncherParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.BattleFuryParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "duration", 
    "gainPerHit", 
    "gainPerKill", 
    "getDefaultMechanicsMiscAttributes", 
    "maxLevel", 
    "reloadSpdBonus"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.shared_components.BattleFuryParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BattleFuryParams"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.shared_components.BattleFuryParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BattleFuryParams"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.shared_components.BattleFuryParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BattleFuryParams"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.BustleFeedParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "activationTime", 
    "animationTime", 
    "bustleShotDamageBonusShell0", 
    "bustleShotDamageBonusShell1", 
    "bustleShotReloadFactor", 
    "bustleShotsIndices", 
    "deactivationTime", 
    "getBustleShotDamageBonusShell", 
    "getDefaultMechanicsMiscAttributes", 
    "modifiers"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.BustleFeedParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BustleFeedParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.BustleFeedParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BustleFeedParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.BustleFeedParams.getBustleShotDamageBonusShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BustleFeedParams"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.BustleFeedParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.BustleFeedParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.Camouflage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Camouflage(tiling, exclusionMask, density, aoTextureSize)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aoTextureSize", 
    "density", 
    "exclusionMask", 
    "tiling"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Camouflage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Camouflage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage.aoTextureSize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage.density

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage.exclusionMask

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.Camouflage.tiling

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.ChargeShotParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "damageFactorsPerLevel", 
    "getDefaultMechanicsMiscAttributes", 
    "maxLevel", 
    "shotBlockTime", 
    "timePerLevel"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ChargeShotParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ChargeShotParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ChargeShotParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ChargeableBurstParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "burstDispersionFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "penetrationCount"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ChargeableBurstParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeableBurstParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ChargeableBurstParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeableBurstParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ChargeableBurstParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeableBurstParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ChargeableBurstParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ChargeableBurstParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ConcentrationModeParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "reloadTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.ConcentrationModeParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ConcentrationModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.ConcentrationModeParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ConcentrationModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.ConcentrationModeParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ConcentrationModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.CrestMovingParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MECHANICS_NAME"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.CustomizationSlotDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "anchorDirection", 
    "anchorPosition", 
    "applyTo", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.shared_components.DEBUFFS_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMOBAY", 
    "COMMANDER", 
    "DRIVER", 
    "FIRE", 
    "GUNNER1", 
    "GUNNER2", 
    "LOADER1", 
    "LOADER2", 
    "OVERTURN", 
    "RADIOMAN1", 
    "RADIOMAN2", 
    "STUN", 
    "_NAME_TO_IDX", 
    "getIdx"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.DEBUFFS_TYPES.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.DEBUFFS_TYPES"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.DEFAULT_CAMOUFLAGE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "tiling", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exclusionMask", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "density", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "aoTextureSize", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.DEFAULT_MATERIAL_INFO

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    {
      "name": "kind", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "armor", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "extra", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "multipleExtra", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "vehicleDamageFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "useArmorHomogenization", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "useHitAngle", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "useAntifragmentationLining", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "mayRicochet", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "collideOnceOnly", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "checkCaliberForRicochet", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "checkCaliberForHitAngleNorm", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "damageKind", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "chanceToHitByProjectile", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "chanceToHitByExplosion", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "continueTraceIfNoHit", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "tags", 
      "type": "__builtin__.frozenset"
    }
  ], 
  "class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.DebuffsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_DebuffsParams__origin", 
    "_readMechanicsParams", 
    "debuffs", 
    "mechanicVariant", 
    "modifiers"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.DebuffsParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.DebuffsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.DeviceHealth

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "chanceToHit", 
    "healthBurnPerSec", 
    "healthRegenPerSec", 
    "hysteresisHealth", 
    "invulnerable", 
    "maxHealth", 
    "maxRegenHealth", 
    "maxRepairCost", 
    "repairCost", 
    "repairSpeedLimiter", 
    "repairTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface

### items.components.shared_components.DeviceHealth.maxRepairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.DeviceHealth"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface

### items.components.shared_components.EMPTY_CAMOUFLAGE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "tiling", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exclusionMask", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "density", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "aoTextureSize", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "items.components.shared_components.Camouflage"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EmblemSlot(rayStart, rayEnd, rayUp, size, hideIfDamaged, type, isMirrored, isUVProportional, emblemId, slotId, applyToFabric, compatibleModels)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyToFabric", 
    "compatibleModels", 
    "emblemId", 
    "hideIfDamaged", 
    "isMirrored", 
    "isUVProportional", 
    "rayEnd", 
    "rayStart", 
    "rayUp", 
    "size", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EmblemSlot object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EmblemSlot object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.applyToFabric

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.compatibleModels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.emblemId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.hideIfDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.isUVProportional

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.rayEnd

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.rayStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.rayUp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.EmblemSlot.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ExtraShotClipParams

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

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ExtraShotClipParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ExtraShotClipParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ExtraShotClipParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ExtraShotClipParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ExtraShotClipParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ExtraShotClipParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ExtraShotClipParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ExtraShotClipParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ExtraShotClipParams.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ExtraShotClipParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.GunMechanicsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPONENT_TYPE_ID", 
    "gunInstallationSlot", 
    "setGunInstallationSlot"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.GunMechanicsParams.setGunInstallationSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.GunMechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.HEATING_ZONES_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.HEATING_ZONES_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.HEATING_ZONES_GUN_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.HeatingZonesGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "ZONE_STATE", 
    "_readMechanicsParams", 
    "isActiveMechanics", 
    "zones"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.HeatingZonesGunParams.ZONE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.HeatingZonesGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.HeatingZonesGunParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.HeatingZonesGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.HeatingZonesGunParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.HeatingZonesGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.I18nComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_I18nComponent__converted", 
    "_I18nComponent__description", 
    "_I18nComponent__longDescriptionSpecial", 
    "_I18nComponent__longFilterAlertSpecial", 
    "_I18nComponent__shortDescriptionSpecial", 
    "_I18nComponent__shortFilterAlertSpecial", 
    "_I18nComponent__shortString", 
    "_I18nComponent__userString", 
    "description", 
    "longDescriptionSpecial", 
    "longFilterAlertSpecial", 
    "shortDescriptionSpecial", 
    "shortFilterAlertSpecial", 
    "shortString", 
    "userString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.longFilterAlertSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.shortFilterAlertSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.shortString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nComponent.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nExposedComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_I18nExposedComponent__descriptionKey", 
    "_I18nExposedComponent__longDescriptionSpecialKey", 
    "_I18nExposedComponent__name", 
    "_I18nExposedComponent__shortDescriptionSpecialKey", 
    "_I18nExposedComponent__userKey", 
    "descriptionKey", 
    "longDescriptionSpecialKey", 
    "name", 
    "shortDescriptionSpecialKey", 
    "userKey"
  ], 
  "bases": [
    "items.components.shared_components.I18nComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nExposedComponent.descriptionKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nExposedComponent.longDescriptionSpecialKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nExposedComponent.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nExposedComponent.shortDescriptionSpecialKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nExposedComponent.userKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nString

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_I18nString__converted", 
    "_I18nString__value", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.I18nString.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nString"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### items.components.shared_components.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ITEM_TYPES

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

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImprovedRammingParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "damageBonusBasicFactor", 
    "damageBonusChangeFactor", 
    "damageBonusStageSize", 
    "damageValueToShowAnimation", 
    "effectSpeedThreshold", 
    "getDefaultMechanicsMiscAttributes", 
    "reductionDamageBonusBasicFactor", 
    "reductionDamageBonusChangeFactor", 
    "reductionDamageBonusStageSize", 
    "trackDamageBonusBasicFactor", 
    "trackDamageBonusChangeFactor", 
    "trackDamageBonusStageSize"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImprovedRammingParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ImprovedRammingParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImprovedRammingParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ImprovedRammingParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImprovedRammingParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ImprovedRammingParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ImpulseData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ImpulseData(magnitude, applyPoint, duration)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyPoint", 
    "duration", 
    "magnitude"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImpulseData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImpulseData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImpulseData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImpulseData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImpulseData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImpulseData.applyPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImpulseData.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ImpulseData.magnitude

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.KMH_TO_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.27778

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### items.components.shared_components.LodSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LodSettings(maxLodDistance, maxPriority)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "maxLodDistance", 
    "maxPriority"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.LodSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.LodSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.LodSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LodSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.LodSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.LodSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LodSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.LodSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.LodSettings.maxLodDistance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.LodSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.LodSettings.maxPriority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.LodSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.LowChargeShotParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "almostFinishedTime", 
    "getDefaultMechanicsMiscAttributes", 
    "reloadTimeCoefficient"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.LowChargeShotParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.LowChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.LowChargeShotParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.LowChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.LowChargeShotParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.LowChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.MaterialInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MaterialInfo(kind, armor, extra, multipleExtra, vehicleDamageFactor, useArmorHomogenization, useHitAngle, useAntifragmentationLining, mayRicochet, collideOnceOnly, checkCaliberForRicochet, checkCaliberForHitAngleNorm, damageKind, chanceToHitByProjectile, chanceToHitByExplosion, continueTraceIfNoHit, tags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "armor", 
    "chanceToHitByExplosion", 
    "chanceToHitByProjectile", 
    "checkCaliberForHitAngleNorm", 
    "checkCaliberForRicochet", 
    "collideOnceOnly", 
    "continueTraceIfNoHit", 
    "damageKind", 
    "extra", 
    "kind", 
    "mayRicochet", 
    "multipleExtra", 
    "tags", 
    "useAntifragmentationLining", 
    "useArmorHomogenization", 
    "useHitAngle", 
    "vehicleDamageFactor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, Damage and Destruction, Visual Effects

### items.components.shared_components.MaterialInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MaterialInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MaterialInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.armor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.chanceToHitByExplosion

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.chanceToHitByProjectile

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.checkCaliberForHitAngleNorm

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.checkCaliberForRicochet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Graphics and Rendering

### items.components.shared_components.MaterialInfo.collideOnceOnly

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.continueTraceIfNoHit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.damageKind

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.kind

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.mayRicochet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Graphics and Rendering

### items.components.shared_components.MaterialInfo.multipleExtra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.tags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.useAntifragmentationLining

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.useArmorHomogenization

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.useHitAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MaterialInfo.vehicleDamageFactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.shared_components.MechanicsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "COMPONENT_TYPE_ID", 
    "MECHANICS_NAME", 
    "_MechanicsParams__origin", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "_saveOrigin", 
    "applyDynModifiersToMechanics", 
    "applyMiscAttrToMechanics", 
    "createMechanicsParamsOrigin", 
    "getDefaultMechanicsMiscAttributes", 
    "getMechanicsMiscAttributes", 
    "getSubClasses", 
    "isActiveMechanics", 
    "mechanicVariant", 
    "modifiers", 
    "readMechanicsParams", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams._saveOrigin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.applyDynModifiersToMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.applyMiscAttrToMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, miscAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.createMechanicsParamsOrigin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.MechanicsParams.getMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.MechanicsParams.getSubClasses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, xmlCtx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MechanicsParams.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MechanicsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.MiscSlot

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MiscSlot(type, slotId, position, rotation, attachNode)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachNode", 
    "position", 
    "rotation", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.MiscSlot._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MiscSlot._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MiscSlot object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MiscSlot._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MiscSlot object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MiscSlot.attachNode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.MiscSlot.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MiscSlot.rotation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MiscSlot.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.MiscSlot.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ModelStatesPaths

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ModelStatesPaths__destroyed", 
    "_ModelStatesPaths__exploded", 
    "_ModelStatesPaths__undamaged", 
    "destroyed", 
    "exploded", 
    "getPathByStateName", 
    "undamaged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### items.components.shared_components.ModelStatesPaths.destroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, File System and Packages

### items.components.shared_components.ModelStatesPaths.exploded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### items.components.shared_components.ModelStatesPaths.getPathByStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### items.components.shared_components.ModelStatesPaths.undamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, File System and Packages

### items.components.shared_components.NodesAndGroups

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

NodesAndGroups(nodes, groups, activePostmortem, lodSettings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activePostmortem", 
    "groups", 
    "lodSettings", 
    "nodes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.shared_components.NodesAndGroups._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.NodesAndGroups._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new NodesAndGroups object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.NodesAndGroups._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new NodesAndGroups object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.NodesAndGroups.activePostmortem

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.NodesAndGroups.groups

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.NodesAndGroups.lodSettings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.shared_components.NodesAndGroups.nodes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ObjectSlot

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ObjectSlot(name, type, position, rotation)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "position", 
    "rotation", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ObjectSlot object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ObjectSlot object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot.rotation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ObjectSlot.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingPerSecFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "tempOverheatOffThreshold", 
    "tempOverheatOnThreshold", 
    "tempOverheatWarnThreshold"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatStacksParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_OverheatStacksParams__clampAimLevelBonus", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "aimBonus", 
    "aimLevelBonus", 
    "applyMiscAttrToMechanics", 
    "configure", 
    "coolingTime", 
    "delayTimerDuration", 
    "dmgBonus", 
    "dmgLevelBonus", 
    "gainMaxSpd", 
    "gainTime", 
    "getDefaultMechanicsMiscAttributes", 
    "heatingTime", 
    "levelDec", 
    "levelInc", 
    "levelMax"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatStacksParams._OverheatStacksParams__clampAimLevelBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (aimLevelBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.OverheatStacksParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatStacksParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.OverheatStacksParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatStacksParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.OverheatStacksParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatStacksParams.applyMiscAttrToMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, miscAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.OverheatStacksParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.OverheatStacksParams.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.OverheatStacksParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### items.components.shared_components.OverheatStacksParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.OverheatStacksParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.PillboxSiegeModeParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "getDefaultMechanicsMiscAttributes", 
    "switchDriveToPillboxTime", 
    "switchPillboxToDriveTime", 
    "switchPillboxToSiegeTime", 
    "switchSiegeToPillboxTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.PillboxSiegeModeParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PillboxSiegeModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.PillboxSiegeModeParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PillboxSiegeModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.PillboxSiegeModeParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PillboxSiegeModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.PowerModeParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_VEHICLE_PARAMS", 
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "accelerationFactor", 
    "attenuationFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "gracePeriod", 
    "modeDuration", 
    "modeThreshold", 
    "speedThreshold", 
    "vehicleParams"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.PowerModeParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PowerModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.PowerModeParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PowerModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.PowerModeParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PowerModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ProjectionDecalSlotDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "anchorShift", 
    "canBeMirroredVertically", 
    "clipAngle", 
    "compatibleModels", 
    "doubleSided", 
    "hiddenForUser", 
    "itemId", 
    "modificationOrder", 
    "options", 
    "position", 
    "rotation", 
    "scale", 
    "scaleFactors", 
    "showOn", 
    "slotId", 
    "tags", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunDamageFactors

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "maxFactor", 
    "minFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_MAX_STAGES", 
    "_PropellantGunParams__applyDamageFactor", 
    "_applyMechanicsAttrs", 
    "_readChargeStages", 
    "_readMechanicsParams", 
    "applyDynModifiersToMechanics", 
    "chargeDelay", 
    "chargeSpendingAfterShot", 
    "chargeStages", 
    "chargingPerSec", 
    "dischargingPerSec", 
    "forbiddenShells", 
    "getDefaultMechanicsMiscAttributes", 
    "maxCharge", 
    "maxOvercharge", 
    "overchargeSwitchCooldown", 
    "shouldPauseOnReload"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams._PropellantGunParams__applyDamageFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factorType, value, isOvercharge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams._readChargeStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams.applyDynModifiersToMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.PropellantGunParams.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunParams.maxOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PropellantGunStage(maxCharge, modifiers, isOvercharge, damageFactorLimits)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "damageFactorLimits", 
    "isOvercharge", 
    "maxCharge", 
    "modifiers"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PropellantGunStage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PropellantGunStage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage.damageFactorLimits

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage.isOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.PropellantGunStage.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.RechargeableNitroParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_RechargeableNitroParams__applyMulModifier", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "addMaxSpeedForwardBonus", 
    "addRotationSpeedBonus", 
    "cooldown", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "reloadTime", 
    "threshold"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifierType, modifierName, bonusValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.RechargeableNitroParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.RechargeableNitroParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.RechargeableNitroParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ReflectionMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### items.components.shared_components.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ReflectionMetaclass"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### items.components.shared_components.SIGHT_POINTER_COMMON_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SecondaryGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_generateMechanicMiscAttributes", 
    "_readMechanicsParams", 
    "dependentOnMainGun", 
    "getDefaultMechanicsMiscAttributes", 
    "getMechanicsMiscAttributes", 
    "initiationTime", 
    "isActiveMechanics"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SecondaryGunParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SecondaryGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SecondaryGunParams._generateMechanicMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gunDescr=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SecondaryGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.SecondaryGunParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SecondaryGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SecondaryGunParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SecondaryGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.SecondaryGunParams.getMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SecondaryGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.SecondaryGunParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SecondaryGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.ShellCalibrationBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "dmgBonus", 
    "modifiers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellCalibrationParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "applyDynModifiersToMechanics", 
    "forbiddenShells", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "nonPenBonuses", 
    "penBonuses"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellCalibrationParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellCalibrationParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellCalibrationParams.applyDynModifiersToMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellCalibrationParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.ShellCalibrationParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellSwitcherParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "isActiveMechanics", 
    "modifiedShells"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellSwitcherParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellSwitcherParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.ShellSwitcherParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.ShellSwitcherParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SightPointerAbilityStage(id, duration, angle, visionModifiers, vehicleModifiers)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "angle", 
    "duration", 
    "id", 
    "vehicleModifiers", 
    "visionModifiers"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.SightPointerAbilityStage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SightPointerAbilityStage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SightPointerAbilityStage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage.angle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerAbilityStage.vehicleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.SightPointerAbilityStage.visionModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_MAX_STAGES", 
    "_MIN_DURATION", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "_readStages", 
    "activeStages", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "initialDeployTime", 
    "reloadTime", 
    "selfReveal", 
    "selfRevealVisionTime", 
    "sightPointerStages"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerParams._readStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerParams.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SightPointerParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SightPointerParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### items.components.shared_components.SpecBoostModeParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "deployTime", 
    "duration", 
    "reloadTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.SpecBoostModeParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SpecBoostModeParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.shared_components.SpeedTriggerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SpeedTriggerData(enableSpeed, hysteresisSpeed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enableSpeed", 
    "hysteresisSpeed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.shared_components.SpeedTriggerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.shared_components.SpeedTriggerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SpeedTriggerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.shared_components.SpeedTriggerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SpeedTriggerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.shared_components.SpeedTriggerData.enableSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.shared_components.SpeedTriggerData.hysteresisSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.shared_components.StagedJetBoostersParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readCustomRotationPoints", 
    "_readMechanicsParams", 
    "customRotationPoints", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "impulseSpeedLimits", 
    "modifiers", 
    "reloadTime", 
    "reuseCount"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StagedJetBoostersParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StagedJetBoostersParams._readCustomRotationPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StagedJetBoostersParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StagedJetBoostersParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.StanceDanceParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "activeFightAccuracyBonus", 
    "activeFightAfterShotDispersionBonus", 
    "activeFightAimSpeedBonus", 
    "activeFightCost", 
    "activeFightDuration", 
    "activeFightReloadSpdBonus", 
    "activeFightStabilizeBonus", 
    "activeTurboBkwdSpdBonusKmh", 
    "activeTurboCost", 
    "activeTurboDuration", 
    "activeTurboEnginePowerBonus", 
    "activeTurboFwdSpdBonusKmh", 
    "activeTurboRammingDmgBonus", 
    "activeTurboRotationSpeedDebuff", 
    "gainEnergyTime", 
    "gainFightEnergyPoints", 
    "gainTurboEnergyBonusPoints", 
    "gainTurboEnergyPoints", 
    "gainTurboEnergySpdLimitKmh", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "maxEnergy", 
    "passiveFightEnergyBonusPerHit", 
    "passiveTurboAccuracyDebuff", 
    "passiveTurboAfterShotDispersionDebuff", 
    "passiveTurboAimSpeedDebuff", 
    "passiveTurboBkwdSpdBonusKmh", 
    "passiveTurboEnginePowerBonus", 
    "passiveTurboFwdSpdBonusKmh", 
    "passiveTurboStabilizeDebuff", 
    "timeSwitchStance"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StanceDanceParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StanceDanceParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StanceDanceParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StanceDanceParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StanceDanceParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StanceDanceParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.StationaryReloadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "finishingDelay", 
    "finishingSpeedFactor", 
    "fixAngles", 
    "getDefaultMechanicsMiscAttributes", 
    "preparingDelay", 
    "preparingSpeedFactor"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StationaryReloadParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StationaryReloadParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StationaryReloadParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StationaryReloadParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.StationaryReloadParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.StationaryReloadParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.SupportWeaponParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "isActiveMechanics"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SupportWeaponParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SupportWeaponParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SupportWeaponParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SupportWeaponParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.SwingingSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SwingingSettings(lodDist, sensitivityToImpulse, pitchParams, rollParams)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodDist", 
    "pitchParams", 
    "rollParams", 
    "sensitivityToImpulse"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SwingingSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SwingingSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings.lodDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings.pitchParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings.rollParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.SwingingSettings.sensitivityToImpulse

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.shared_components.TargetDesignatorParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_TargetDesignatorParams__origin", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "cooldownTime", 
    "damageIncomeFactor", 
    "deployTime", 
    "getDefaultMechanicsMiscAttributes", 
    "mechanicVariant", 
    "modifiers", 
    "spottedMarkedTime", 
    "unspottedMarkedTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TargetDesignatorParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TargetDesignatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TargetDesignatorParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TargetDesignatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TargetDesignatorParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TargetDesignatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.TemperatureGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingDelay", 
    "coolingPerSec", 
    "getDefaultMechanicsMiscAttributes", 
    "heatingPerShot", 
    "maxTemperature", 
    "thermalStates"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.TemperatureGunParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TemperatureGunParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TemperatureGunThermalState(temperature, modifiers)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modifiers", 
    "temperature"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TemperatureGunThermalState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TemperatureGunThermalState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalState.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalState.temperature

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MAX_THERMAL_STATES", 
    "readThermalStates", 
    "states", 
    "thermalStateHysteresis"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TemperatureGunThermalStates.readThermalStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers, mechanicName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TemperatureGunThermalStates"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.TickedImpulseData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TickedImpulseData(cooldown, magnitudePerTick, applyPoint)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyPoint", 
    "cooldown", 
    "magnitudePerTick"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.TickedImpulseData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.TickedImpulseData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TickedImpulseData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.TickedImpulseData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TickedImpulseData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.TickedImpulseData.applyPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.TickedImpulseData.cooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.TickedImpulseData.magnitudePerTick

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.VehicleMechanic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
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
    "SPEC_BOOST_MODE", 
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
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "find"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.VehicleMechanic._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.VehicleMechanic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.VehicleMechanic.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.VehicleMechanic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.shared_components.WheeledDashParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "readReloadTimeBoostData", 
    "reloadTime", 
    "speedReloadTimeFactor", 
    "speedTrigger", 
    "tickedImpulse"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.WheeledDashParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.WheeledDashParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.WheeledDashParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.WheeledDashParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.WheeledDashParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.WheeledDashParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.shared_components.WheeledDashParams.readReloadTimeBoostData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shared_components.WheeledDashParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components._I18nConvertedFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DESCRIPTION", 
    "LONG_DESCRIPTION_SPECIAL", 
    "LONG_FILTER_ALERT_SPECIAL", 
    "SHORT_DESCRIPTION_SPECIAL", 
    "SHORT_FILTER_ALERT_SPECIAL", 
    "SHORT_STRING", 
    "UNDEFINED", 
    "USER_STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.addMechanicsParamsAttrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrsSet)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.isclose

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.lmap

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Maps and Environment

### items.components.shared_components.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.partial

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

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.radians

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

radians(x)

Convert angle x from degrees to radians.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.readImpulseData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.readMechanicVariant

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.readShellCDsByName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### items.components.shared_components.readTickedImpulseData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.shared_components.reflectedNamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.shared_components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### items.components.shared_components.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### items.components.shared_components.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- items.components.shared_components.TemperatureGunThermalState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.TemperatureGunThermalState - **DECLARES_PROPERTY** -> items.components.shared_components.TemperatureGunThermalState.temperature (Runtime property descriptor)
- items.components.shared_components.TemperatureGunThermalState - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunThermalState._make (Runtime class dictionary)
- items.components.shared_components.TemperatureGunThermalState - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunThermalState._replace (Runtime class dictionary)
- items.components.shared_components.TemperatureGunThermalState - **DECLARES_PROPERTY** -> items.components.shared_components.TemperatureGunThermalState.modifiers (Runtime property descriptor)
- items.components.shared_components.TemperatureGunThermalState - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunThermalState._asdict (Runtime class dictionary)
- items.components.shared_components.PowerModeParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.PowerModeParams - **DECLARES_METHOD** -> items.components.shared_components.PowerModeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.PowerModeParams - **DECLARES_METHOD** -> items.components.shared_components.PowerModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.PowerModeParams - **DECLARES_METHOD** -> items.components.shared_components.PowerModeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.SwingingSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.SwingingSettings - **DECLARES_PROPERTY** -> items.components.shared_components.SwingingSettings.sensitivityToImpulse (Runtime property descriptor)
- items.components.shared_components.SwingingSettings - **DECLARES_METHOD** -> items.components.shared_components.SwingingSettings._make (Runtime class dictionary)
- items.components.shared_components.SwingingSettings - **DECLARES_METHOD** -> items.components.shared_components.SwingingSettings._replace (Runtime class dictionary)
- items.components.shared_components.SwingingSettings - **DECLARES_PROPERTY** -> items.components.shared_components.SwingingSettings.lodDist (Runtime property descriptor)
- items.components.shared_components.SwingingSettings - **DECLARES_METHOD** -> items.components.shared_components.SwingingSettings._asdict (Runtime class dictionary)
- items.components.shared_components.SwingingSettings - **DECLARES_PROPERTY** -> items.components.shared_components.SwingingSettings.rollParams (Runtime property descriptor)
- items.components.shared_components.SwingingSettings - **DECLARES_PROPERTY** -> items.components.shared_components.SwingingSettings.pitchParams (Runtime property descriptor)
- items.components.shared_components - **IMPORTS** -> items.components.c11n_constants (Runtime module namespace reference)
- items.components.shared_components.AccuracyStacksParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.AccuracyStacksParams - **DECLARES_METHOD** -> items.components.shared_components.AccuracyStacksParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.AccuracyStacksParams - **DECLARES_METHOD** -> items.components.shared_components.AccuracyStacksParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.AccuracyStacksParams - **DECLARES_METHOD** -> items.components.shared_components.AccuracyStacksParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ImprovedRammingParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ImprovedRammingParams - **DECLARES_METHOD** -> items.components.shared_components.ImprovedRammingParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ImprovedRammingParams - **DECLARES_METHOD** -> items.components.shared_components.ImprovedRammingParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ImprovedRammingParams - **DECLARES_METHOD** -> items.components.shared_components.ImprovedRammingParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.StagedJetBoostersParams - **DECLARES_METHOD** -> items.components.shared_components.StagedJetBoostersParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams - **DECLARES_METHOD** -> items.components.shared_components.StagedJetBoostersParams._readCustomRotationPoints (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams - **DECLARES_METHOD** -> items.components.shared_components.StagedJetBoostersParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams - **DECLARES_METHOD** -> items.components.shared_components.StagedJetBoostersParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.getMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.createMechanicsParamsOrigin (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.applyDynModifiersToMechanics (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams._saveOrigin (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.getSubClasses (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams.applyMiscAttrToMechanics (Runtime class dictionary)
- items.components.shared_components.MechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.MechanicsParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.CustomizationSlotDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.TemperatureGunThermalStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.TemperatureGunThermalStates - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunThermalStates.readThermalStates (Runtime class dictionary)
- items.components.shared_components.ModelStatesPaths - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ModelStatesPaths - **DECLARES_PROPERTY** -> items.components.shared_components.ModelStatesPaths.exploded (Runtime property descriptor)
- items.components.shared_components.ModelStatesPaths - **DECLARES_METHOD** -> items.components.shared_components.ModelStatesPaths.getPathByStateName (Runtime class dictionary)
- items.components.shared_components.ModelStatesPaths - **DECLARES_PROPERTY** -> items.components.shared_components.ModelStatesPaths.destroyed (Runtime property descriptor)
- items.components.shared_components.ModelStatesPaths - **DECLARES_PROPERTY** -> items.components.shared_components.ModelStatesPaths.undamaged (Runtime property descriptor)
- items.components.shared_components - **EXPOSES_RUNTIME_INSTANCE** -> items.components.shared_components.Camouflage (Instance found in module global namespace)
- items.components.shared_components.SIGHT_POINTER_COMMON_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.I18nString - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.I18nString - **DECLARES_PROPERTY** -> items.components.shared_components.I18nString.value (Runtime property descriptor)
- items.components.shared_components._I18nConvertedFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ProjectionDecalSlotDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.AutoreloaderSurgeParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.AutoreloaderSurgeParams - **DECLARES_METHOD** -> items.components.shared_components.AutoreloaderSurgeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.AutoreloaderSurgeParams - **DECLARES_METHOD** -> items.components.shared_components.AutoreloaderSurgeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.AutoreloaderSurgeParams - **DECLARES_METHOD** -> items.components.shared_components.AutoreloaderSurgeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components - **IMPORTS** -> typing (Runtime module namespace reference)
- items.components.shared_components.I18nComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.longFilterAlertSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.description (Runtime property descriptor)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.shortString (Runtime property descriptor)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.longDescriptionSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.userString (Runtime property descriptor)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.shortDescriptionSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nComponent.shortFilterAlertSpecial (Runtime property descriptor)
- items.components.shared_components.SupportWeaponParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.SupportWeaponParams - **DECLARES_METHOD** -> items.components.shared_components.SupportWeaponParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SupportWeaponParams - **DECLARES_METHOD** -> items.components.shared_components.SupportWeaponParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.TickedImpulseData - **DECLARES_METHOD** -> items.components.shared_components.TickedImpulseData._make (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData - **DECLARES_METHOD** -> items.components.shared_components.TickedImpulseData._replace (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData - **DECLARES_PROPERTY** -> items.components.shared_components.TickedImpulseData.cooldown (Runtime property descriptor)
- items.components.shared_components.TickedImpulseData - **DECLARES_PROPERTY** -> items.components.shared_components.TickedImpulseData.applyPoint (Runtime property descriptor)
- items.components.shared_components.TickedImpulseData - **DECLARES_METHOD** -> items.components.shared_components.TickedImpulseData._asdict (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData - **DECLARES_PROPERTY** -> items.components.shared_components.TickedImpulseData.magnitudePerTick (Runtime property descriptor)
- items.components.shared_components.DeviceHealth - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.DeviceHealth - **DECLARES_PROPERTY** -> items.components.shared_components.DeviceHealth.maxRepairCost (Runtime property descriptor)
- items.components.shared_components.StationaryReloadParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.StationaryReloadParams - **DECLARES_METHOD** -> items.components.shared_components.StationaryReloadParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.StationaryReloadParams - **DECLARES_METHOD** -> items.components.shared_components.StationaryReloadParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.StationaryReloadParams - **DECLARES_METHOD** -> items.components.shared_components.StationaryReloadParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.AuxiliaryRocketLauncherParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.AuxiliaryRocketLauncherParams - **DECLARES_METHOD** -> items.components.shared_components.AuxiliaryRocketLauncherParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.AuxiliaryRocketLauncherParams - **DECLARES_METHOD** -> items.components.shared_components.AuxiliaryRocketLauncherParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.components.shared_components.Camouflage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.Camouflage - **DECLARES_METHOD** -> items.components.shared_components.Camouflage._make (Runtime class dictionary)
- items.components.shared_components.Camouflage - **DECLARES_METHOD** -> items.components.shared_components.Camouflage._replace (Runtime class dictionary)
- items.components.shared_components.Camouflage - **DECLARES_METHOD** -> items.components.shared_components.Camouflage._asdict (Runtime class dictionary)
- items.components.shared_components.Camouflage - **DECLARES_PROPERTY** -> items.components.shared_components.Camouflage.tiling (Runtime property descriptor)
- items.components.shared_components.Camouflage - **DECLARES_PROPERTY** -> items.components.shared_components.Camouflage.aoTextureSize (Runtime property descriptor)
- items.components.shared_components.Camouflage - **DECLARES_PROPERTY** -> items.components.shared_components.Camouflage.density (Runtime property descriptor)
- items.components.shared_components.Camouflage - **DECLARES_PROPERTY** -> items.components.shared_components.Camouflage.exclusionMask (Runtime property descriptor)
- items.components.shared_components.StanceDanceParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.StanceDanceParams - **DECLARES_METHOD** -> items.components.shared_components.StanceDanceParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.StanceDanceParams - **DECLARES_METHOD** -> items.components.shared_components.StanceDanceParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.StanceDanceParams - **DECLARES_METHOD** -> items.components.shared_components.StanceDanceParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- items.components.shared_components.ShellCalibrationBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ConcentrationModeParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ConcentrationModeParams - **DECLARES_METHOD** -> items.components.shared_components.ConcentrationModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ConcentrationModeParams - **DECLARES_METHOD** -> items.components.shared_components.ConcentrationModeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ConcentrationModeParams - **DECLARES_METHOD** -> items.components.shared_components.ConcentrationModeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.SecondaryGunParams - **DECLARES_METHOD** -> items.components.shared_components.SecondaryGunParams.getMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams - **DECLARES_METHOD** -> items.components.shared_components.SecondaryGunParams._generateMechanicMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams - **DECLARES_METHOD** -> items.components.shared_components.SecondaryGunParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams - **DECLARES_METHOD** -> items.components.shared_components.SecondaryGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams - **DECLARES_METHOD** -> items.components.shared_components.SecondaryGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams - **DECLARES_METHOD** -> items.components.shared_components.SecondaryGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.HeatingZonesGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.HeatingZonesGunParams - **DECLARES_METHOD** -> items.components.shared_components.HeatingZonesGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.HeatingZonesGunParams - **DECLARES_METHOD** -> items.components.shared_components.HeatingZonesGunParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.HeatingZonesGunParams - **DECLARES_METHOD** -> items.components.shared_components.HeatingZonesGunParams.ZONE_STATE (Runtime class dictionary)
- items.components.shared_components - **EXPOSES_RUNTIME_INSTANCE** -> items.components.shared_components.Camouflage (Instance found in module global namespace)
- items.components.shared_components.ObjectSlot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.ObjectSlot - **DECLARES_METHOD** -> items.components.shared_components.ObjectSlot._make (Runtime class dictionary)
- items.components.shared_components.ObjectSlot - **DECLARES_METHOD** -> items.components.shared_components.ObjectSlot._replace (Runtime class dictionary)
- items.components.shared_components.ObjectSlot - **DECLARES_METHOD** -> items.components.shared_components.ObjectSlot._asdict (Runtime class dictionary)
- items.components.shared_components.ObjectSlot - **DECLARES_PROPERTY** -> items.components.shared_components.ObjectSlot.rotation (Runtime property descriptor)
- items.components.shared_components.ObjectSlot - **DECLARES_PROPERTY** -> items.components.shared_components.ObjectSlot.name (Runtime property descriptor)
- items.components.shared_components.ObjectSlot - **DECLARES_PROPERTY** -> items.components.shared_components.ObjectSlot.position (Runtime property descriptor)
- items.components.shared_components.ObjectSlot - **DECLARES_PROPERTY** -> items.components.shared_components.ObjectSlot.type (Runtime property descriptor)
- items.components.shared_components.AttachmentSlotDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.AttachmentSlotDescription - **DECLARES_PROPERTY** -> items.components.shared_components.AttachmentSlotDescription.scaleFactorId (Runtime property descriptor)
- items.components.shared_components.PropellantGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.PropellantGunParams - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunParams._readChargeStages (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunParams._PropellantGunParams__applyDamageFactor (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams - **DECLARES_PROPERTY** -> items.components.shared_components.PropellantGunParams.maxOvercharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunParams - **DECLARES_PROPERTY** -> items.components.shared_components.PropellantGunParams.maxCharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunParams - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunParams.applyDynModifiersToMechanics (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.HEATING_ZONES_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.HEATING_ZONES_GUN_STATE - **DECLARES_METHOD** -> items.components.shared_components.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- items.components.shared_components - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- items.components.shared_components.BattleFuryParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.BattleFuryParams - **DECLARES_METHOD** -> items.components.shared_components.BattleFuryParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.BattleFuryParams - **DECLARES_METHOD** -> items.components.shared_components.BattleFuryParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.BattleFuryParams - **DECLARES_METHOD** -> items.components.shared_components.BattleFuryParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.DebuffsParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.DebuffsParams - **DECLARES_METHOD** -> items.components.shared_components.DebuffsParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.DEBUFFS_TYPES - **DECLARES_METHOD** -> items.components.shared_components.DEBUFFS_TYPES.getIdx (Runtime class dictionary)
- items.components.shared_components.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ShellCalibrationParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ShellCalibrationParams - **DECLARES_METHOD** -> items.components.shared_components.ShellCalibrationParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams - **DECLARES_METHOD** -> items.components.shared_components.ShellCalibrationParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams - **DECLARES_METHOD** -> items.components.shared_components.ShellCalibrationParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams - **DECLARES_METHOD** -> items.components.shared_components.ShellCalibrationParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams - **DECLARES_METHOD** -> items.components.shared_components.ShellCalibrationParams.applyDynModifiersToMechanics (Runtime class dictionary)
- items.components.shared_components.TargetDesignatorParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.TargetDesignatorParams - **DECLARES_METHOD** -> items.components.shared_components.TargetDesignatorParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.TargetDesignatorParams - **DECLARES_METHOD** -> items.components.shared_components.TargetDesignatorParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.TargetDesignatorParams - **DECLARES_METHOD** -> items.components.shared_components.TargetDesignatorParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.TemperatureGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.TemperatureGunParams - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.TemperatureGunParams - **DECLARES_PROPERTY** -> items.components.shared_components.TemperatureGunParams.maxTemperature (Runtime property descriptor)
- items.components.shared_components.TemperatureGunParams - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.TemperatureGunParams - **DECLARES_METHOD** -> items.components.shared_components.TemperatureGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.PropellantGunStage - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunStage._make (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage - **DECLARES_PROPERTY** -> items.components.shared_components.PropellantGunStage.isOvercharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunStage._replace (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage - **DECLARES_PROPERTY** -> items.components.shared_components.PropellantGunStage.maxCharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage - **DECLARES_METHOD** -> items.components.shared_components.PropellantGunStage._asdict (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage - **DECLARES_PROPERTY** -> items.components.shared_components.PropellantGunStage.modifiers (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage - **DECLARES_PROPERTY** -> items.components.shared_components.PropellantGunStage.damageFactorLimits (Runtime property descriptor)
- items.components.shared_components - **EXPOSES_RUNTIME_INSTANCE** -> items.components.shared_components.MaterialInfo (Instance found in module global namespace)
- items.components.shared_components.SightPointerParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.SightPointerParams - **DECLARES_METHOD** -> items.components.shared_components.SightPointerParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.SightPointerParams - **DECLARES_METHOD** -> items.components.shared_components.SightPointerParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SightPointerParams - **DECLARES_PROPERTY** -> items.components.shared_components.SightPointerParams.duration (Runtime property descriptor)
- items.components.shared_components.SightPointerParams - **DECLARES_METHOD** -> items.components.shared_components.SightPointerParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SightPointerParams - **DECLARES_METHOD** -> items.components.shared_components.SightPointerParams._readStages (Runtime class dictionary)
- items.components.shared_components.PillboxSiegeModeParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.PillboxSiegeModeParams - **DECLARES_METHOD** -> items.components.shared_components.PillboxSiegeModeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.PillboxSiegeModeParams - **DECLARES_METHOD** -> items.components.shared_components.PillboxSiegeModeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.PillboxSiegeModeParams - **DECLARES_METHOD** -> items.components.shared_components.PillboxSiegeModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.I18nExposedComponent - **INHERITS** -> items.components.shared_components.I18nComponent (Runtime class __bases__)
- items.components.shared_components.I18nExposedComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nExposedComponent.shortDescriptionSpecialKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nExposedComponent.name (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nExposedComponent.longDescriptionSpecialKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nExposedComponent.userKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent - **DECLARES_PROPERTY** -> items.components.shared_components.I18nExposedComponent.descriptionKey (Runtime property descriptor)
- items.components.shared_components.VehicleMechanic - **INHERITS** -> enum.Enum (Runtime class __bases__)
- items.components.shared_components.VehicleMechanic - **DECLARES_METHOD** -> items.components.shared_components.VehicleMechanic.find (Runtime class dictionary)
- items.components.shared_components.VehicleMechanic - **DECLARES_METHOD** -> items.components.shared_components.VehicleMechanic._member_type_ (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ChargeableBurstParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeableBurstParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeableBurstParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeableBurstParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeableBurstParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.SpeedTriggerData - **DECLARES_METHOD** -> items.components.shared_components.SpeedTriggerData._replace (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData - **DECLARES_METHOD** -> items.components.shared_components.SpeedTriggerData._make (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData - **DECLARES_PROPERTY** -> items.components.shared_components.SpeedTriggerData.hysteresisSpeed (Runtime property descriptor)
- items.components.shared_components.SpeedTriggerData - **DECLARES_METHOD** -> items.components.shared_components.SpeedTriggerData._asdict (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData - **DECLARES_PROPERTY** -> items.components.shared_components.SpeedTriggerData.enableSpeed (Runtime property descriptor)
- items.components.shared_components.PropellantGunDamageFactors - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.LowChargeShotParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.LowChargeShotParams - **DECLARES_METHOD** -> items.components.shared_components.LowChargeShotParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.LowChargeShotParams - **DECLARES_METHOD** -> items.components.shared_components.LowChargeShotParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.LowChargeShotParams - **DECLARES_METHOD** -> items.components.shared_components.LowChargeShotParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.NodesAndGroups - **DECLARES_METHOD** -> items.components.shared_components.NodesAndGroups._make (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups - **DECLARES_METHOD** -> items.components.shared_components.NodesAndGroups._replace (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups - **DECLARES_METHOD** -> items.components.shared_components.NodesAndGroups._asdict (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups - **DECLARES_PROPERTY** -> items.components.shared_components.NodesAndGroups.groups (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups - **DECLARES_PROPERTY** -> items.components.shared_components.NodesAndGroups.activePostmortem (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups - **DECLARES_PROPERTY** -> items.components.shared_components.NodesAndGroups.lodSettings (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups - **DECLARES_PROPERTY** -> items.components.shared_components.NodesAndGroups.nodes (Runtime property descriptor)
- items.components.shared_components - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.components.shared_components.AttachmentSize - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components - **IMPORTS** -> items.components.path_builder (Runtime module namespace reference)
- items.components.shared_components.WheeledDashParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.WheeledDashParams - **DECLARES_METHOD** -> items.components.shared_components.WheeledDashParams.readReloadTimeBoostData (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams - **DECLARES_METHOD** -> items.components.shared_components.WheeledDashParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams - **DECLARES_METHOD** -> items.components.shared_components.WheeledDashParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams - **DECLARES_METHOD** -> items.components.shared_components.WheeledDashParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_METHOD** -> items.components.shared_components.SightPointerAbilityStage._make (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_PROPERTY** -> items.components.shared_components.SightPointerAbilityStage.vehicleModifiers (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_METHOD** -> items.components.shared_components.SightPointerAbilityStage._replace (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_METHOD** -> items.components.shared_components.SightPointerAbilityStage._asdict (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_PROPERTY** -> items.components.shared_components.SightPointerAbilityStage.duration (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_PROPERTY** -> items.components.shared_components.SightPointerAbilityStage.visionModifiers (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_PROPERTY** -> items.components.shared_components.SightPointerAbilityStage.angle (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage - **DECLARES_PROPERTY** -> items.components.shared_components.SightPointerAbilityStage.id (Runtime property descriptor)
- items.components.shared_components.MiscSlot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.MiscSlot - **DECLARES_METHOD** -> items.components.shared_components.MiscSlot._make (Runtime class dictionary)
- items.components.shared_components.MiscSlot - **DECLARES_PROPERTY** -> items.components.shared_components.MiscSlot.slotId (Runtime property descriptor)
- items.components.shared_components.MiscSlot - **DECLARES_METHOD** -> items.components.shared_components.MiscSlot._replace (Runtime class dictionary)
- items.components.shared_components.MiscSlot - **DECLARES_METHOD** -> items.components.shared_components.MiscSlot._asdict (Runtime class dictionary)
- items.components.shared_components.MiscSlot - **DECLARES_PROPERTY** -> items.components.shared_components.MiscSlot.rotation (Runtime property descriptor)
- items.components.shared_components.MiscSlot - **DECLARES_PROPERTY** -> items.components.shared_components.MiscSlot.attachNode (Runtime property descriptor)
- items.components.shared_components.MiscSlot - **DECLARES_PROPERTY** -> items.components.shared_components.MiscSlot.position (Runtime property descriptor)
- items.components.shared_components.MiscSlot - **DECLARES_PROPERTY** -> items.components.shared_components.MiscSlot.type (Runtime property descriptor)
- items.components.shared_components.BustleFeedParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.BustleFeedParams - **DECLARES_METHOD** -> items.components.shared_components.BustleFeedParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams - **DECLARES_METHOD** -> items.components.shared_components.BustleFeedParams.getBustleShotDamageBonusShell (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams - **DECLARES_METHOD** -> items.components.shared_components.BustleFeedParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams - **DECLARES_METHOD** -> items.components.shared_components.BustleFeedParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.MaterialInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.checkCaliberForRicochet (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.extra (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_METHOD** -> items.components.shared_components.MaterialInfo._make (Runtime class dictionary)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.continueTraceIfNoHit (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.damageKind (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.collideOnceOnly (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_METHOD** -> items.components.shared_components.MaterialInfo._replace (Runtime class dictionary)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.mayRicochet (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_METHOD** -> items.components.shared_components.MaterialInfo._asdict (Runtime class dictionary)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.kind (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.armor (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.useAntifragmentationLining (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.tags (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.vehicleDamageFactor (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.useHitAngle (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.useArmorHomogenization (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.chanceToHitByExplosion (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.chanceToHitByProjectile (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.multipleExtra (Runtime property descriptor)
- items.components.shared_components.MaterialInfo - **DECLARES_PROPERTY** -> items.components.shared_components.MaterialInfo.checkCaliberForHitAngleNorm (Runtime property descriptor)
- items.components.shared_components.ShellSwitcherParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ShellSwitcherParams - **DECLARES_METHOD** -> items.components.shared_components.ShellSwitcherParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ShellSwitcherParams - **DECLARES_METHOD** -> items.components.shared_components.ShellSwitcherParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.GunMechanicsParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.GunMechanicsParams - **DECLARES_METHOD** -> items.components.shared_components.GunMechanicsParams.setGunInstallationSlot (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.RechargeableNitroParams - **DECLARES_METHOD** -> items.components.shared_components.RechargeableNitroParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams - **DECLARES_METHOD** -> items.components.shared_components.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams - **DECLARES_METHOD** -> items.components.shared_components.RechargeableNitroParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams - **DECLARES_METHOD** -> items.components.shared_components.RechargeableNitroParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SpecBoostModeParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.SpecBoostModeParams - **DECLARES_METHOD** -> items.components.shared_components.SpecBoostModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ReflectionMetaclass - **DECLARES_METHOD** -> items.components.shared_components.ReflectionMetaclass.mro (Runtime class dictionary)
- items.components.shared_components.EmblemSlot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.emblemId (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_METHOD** -> items.components.shared_components.EmblemSlot._make (Runtime class dictionary)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.slotId (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.applyToFabric (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_METHOD** -> items.components.shared_components.EmblemSlot._asdict (Runtime class dictionary)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.isUVProportional (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.size (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.rayStart (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_METHOD** -> items.components.shared_components.EmblemSlot._replace (Runtime class dictionary)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.compatibleModels (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.isMirrored (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.rayUp (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.type (Runtime property descriptor)
- items.components.shared_components.EmblemSlot - **DECLARES_PROPERTY** -> items.components.shared_components.EmblemSlot.rayEnd (Runtime property descriptor)
- items.components.shared_components.OverheatStacksParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.OverheatStacksParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatStacksParams.configure (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatStacksParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatStacksParams._OverheatStacksParams__clampAimLevelBonus (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatStacksParams.applyMiscAttrToMechanics (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatStacksParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatStacksParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.components.shared_components.CrestMovingParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ImpulseData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.ImpulseData - **DECLARES_METHOD** -> items.components.shared_components.ImpulseData._make (Runtime class dictionary)
- items.components.shared_components.ImpulseData - **DECLARES_METHOD** -> items.components.shared_components.ImpulseData._replace (Runtime class dictionary)
- items.components.shared_components.ImpulseData - **DECLARES_PROPERTY** -> items.components.shared_components.ImpulseData.magnitude (Runtime property descriptor)
- items.components.shared_components.ImpulseData - **DECLARES_METHOD** -> items.components.shared_components.ImpulseData._asdict (Runtime class dictionary)
- items.components.shared_components.ImpulseData - **DECLARES_PROPERTY** -> items.components.shared_components.ImpulseData.duration (Runtime property descriptor)
- items.components.shared_components.ImpulseData - **DECLARES_PROPERTY** -> items.components.shared_components.ImpulseData.applyPoint (Runtime property descriptor)
- items.components.shared_components.ChargeShotParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ChargeShotParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeShotParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ChargeShotParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeShotParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ChargeShotParams - **DECLARES_METHOD** -> items.components.shared_components.ChargeShotParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.LodSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.LodSettings - **DECLARES_PROPERTY** -> items.components.shared_components.LodSettings.maxLodDistance (Runtime property descriptor)
- items.components.shared_components.LodSettings - **DECLARES_METHOD** -> items.components.shared_components.LodSettings._make (Runtime class dictionary)
- items.components.shared_components.LodSettings - **DECLARES_PROPERTY** -> items.components.shared_components.LodSettings.maxPriority (Runtime property descriptor)
- items.components.shared_components.LodSettings - **DECLARES_METHOD** -> items.components.shared_components.LodSettings._replace (Runtime class dictionary)
- items.components.shared_components.LodSettings - **DECLARES_METHOD** -> items.components.shared_components.LodSettings._asdict (Runtime class dictionary)
- items.components.shared_components - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.components.shared_components.ExtraShotClipParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ExtraShotClipParams - **DECLARES_METHOD** -> items.components.shared_components.ExtraShotClipParams.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams - **DECLARES_METHOD** -> items.components.shared_components.ExtraShotClipParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams - **DECLARES_METHOD** -> items.components.shared_components.ExtraShotClipParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams - **DECLARES_METHOD** -> items.components.shared_components.ExtraShotClipParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams - **DECLARES_METHOD** -> items.components.shared_components.ExtraShotClipParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.OverheatGunParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams - **DECLARES_METHOD** -> items.components.shared_components.OverheatGunParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.RocketAccelerationParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)