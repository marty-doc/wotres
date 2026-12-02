# items.vehicles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.vehicles
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:20

## Objects

### items.vehicles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/vehicles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 478, 
  "attribute_names": [
    "ACTION_LABEL_TO_TYPE", 
    "AIRSTRIKE_DATA", 
    "ALLOWED_CURRENCIES_FOR_BUY_MODIFICATION_STEP", 
    "ALLOWED_CURRENCIES_FOR_CUSTOM_ROLE_SLOT_CHANGE", 
    "ALLOWED_CURRENCIES_FOR_TREE_STEP", 
    "ARTILLERY_DATA", 
    "Any", 
    "ApplyArea", 
    "BattleModifiers", 
    "BattleParams", 
    "BigWorld", 
    "BoundingBoxManager", 
    "BurnoutAnimationConfig", 
    "CAMOUFLAGE_KINDS", 
    "CAMOUFLAGE_KIND_INDICES", 
    "CUSTOM_ROLE_SLOT_CHANGE_PRICE", 
    "Cache", 
    "CamouflageTilingType", 
    "CamouflageTilingTypeNameToType", 
    "CollectorVehicleConsts", 
    "CompositeVehicleDescriptor", 
    "CustomEffect", 
    "CustomEffectsDescriptor", 
    "DAMAGE_STICKERS_DATA", 
    "DEVICE_TANKMAN_NAMES_TO_VEHICLE_EXTRA_NAMES", 
    "DYNAMIC_ATTR_PREFIX", 
    "DamageAbsorptionLabelToType", 
    "DefaultDict", 
    "Dict", 
    "EFFECT_MATERIALS", 
    "EQUIPMENT_TYPES_ORDER", 
    "ERROR_MSG", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "EffectsList", 
    "EmblemSlot", 
    "EnhancementItem", 
    "ExhaustEffectDescriptor", 
    "FORCE_FINITE_SHELL_TAG", 
    "FrozenSet", 
    "Generator", 
    "GunInstallationSlot", 
    "HighExplosiveImpact", 
    "HighExplosiveImpactParams", 
    "HitTesterManager", 
    "IDS_BY_NAMES", 
    "IGR_TYPE", 
    "INFINITE_SHELL_TAG", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_COMMON_ENV", 
    "IS_PROCESS_REPLAY", 
    "IS_RENTALS_ENABLED", 
    "IS_UE_EDITOR", 
    "IS_WEB", 
    "ITEM_DEFS_PATH", 
    "ITEM_TYPES", 
    "ItemsPrices", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LevelsFactor", 
    "List", 
    "MAX_OPTIONAL_DEVICES_SLOTS", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "MODES_WITHOUT_CRYSTAL_EARNINGS", 
    "MODIFIER_FILTER_TYPE", 
    "ModifiersContext", 
    "ModuleKind", 
    "MultiGun", 
    "MultiGunInstance", 
    "NATIONAL_EMBLEMS", 
    "NUM_INSCRIPTION_COLORS", 
    "NUM_SHELLS_SLOTS", 
    "NoneVehicleSelector", 
    "Optional", 
    "POST_PROGRESSION_ALL_PRICES", 
    "POST_PROGRESSION_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_UNLOCK_MODIFICATIONS_PRICES", 
    "PREMIUM_IGR_TAGS", 
    "PostProgressionCache", 
    "PrefabEffects", 
    "ProjectionDecalMatchingTags", 
    "ROLE_LABEL_TO_TYPE", 
    "ROLE_LEVELS", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "RandomizationType", 
    "ReflectionMetaclass", 
    "ReloadEffect", 
    "ResMgr", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "STATIC_ATTR_PREFIX", 
    "SelectorDescFactory", 
    "Set", 
    "ShootImpulseApplicationPoint", 
    "SoftException", 
    "SupplySlotsStorage", 
    "SupplySlotsStorageCache", 
    "TYPE_CHECKING", 
    "TrackBreakMode", 
    "Tuple", 
    "Union", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_DEVICE_INDICES", 
    "VEHICLE_DEVICE_TYPE_NAMES", 
    "VEHICLE_HEALTH_DECIMALS", 
    "VEHICLE_ITEM_TYPES", 
    "VEHICLE_LEVELS_EARN_CRYSTAL", 
    "VEHICLE_MISC_ATTRIBUTE_FACTOR_INDICES", 
    "VEHICLE_MISC_ATTRIBUTE_FACTOR_NAMES", 
    "VEHICLE_MODE", 
    "VEHICLE_MODE_FILE_SUFFIX", 
    "VEHICLE_PHYSICS_TYPE", 
    "VEHICLE_SECRET_TAG", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_TANKMAN_TYPE_NAMES", 
    "VEH_SKILL_TREE_ID_OFFSET", 
    "Vector2", 
    "Vector3", 
    "VehicleComponents", 
    "VehicleDescr", 
    "VehicleDescrType", 
    "VehicleDescriptor", 
    "VehicleList", 
    "VehiclePartName", 
    "VehicleSelector", 
    "VehicleType", 
    "VehicleValue", 
    "Vehicular", 
    "WGPickleSerializer", 
    "WHEEL_SIZE_COEF", 
    "_CHASSIS", 
    "_CUSTOMIZATION_EPOCH", 
    "_CUSTOMIZATION_XML_PATH", 
    "_CacheSerializer", 
    "_DEFAULT_HEALTH_BURN_PER_SEC_LOSS_FRACTION", 
    "_DEFAULT_VEHICLE_ATTRIBUTE_FACTORS", 
    "_EMPTY_CAMOUFLAGE", 
    "_EMPTY_CAMOUFLAGES", 
    "_EMPTY_EMBLEM", 
    "_EMPTY_EMBLEMS", 
    "_EMPTY_INSCRIPTION", 
    "_EMPTY_INSCRIPTIONS", 
    "_ENGINE", 
    "_EQUIPMENT", 
    "_FUEL_TANK", 
    "_GUN", 
    "_ITEM_STATUS", 
    "_OPTIONALDEVICE", 
    "_PREFAB_EFFECTS_XML_PATH", 
    "_RADIO", 
    "_RANGE_4", 
    "_SHELL", 
    "_TANKMAN", 
    "_TURRET", 
    "_VEHICLE", 
    "_VEHICLE_TYPE_XML_PATH", 
    "_auxSerializingData", 
    "_collectComponents", 
    "_collectReqItemsRecursively", 
    "_combineVehicleCompactDescr", 
    "_copyPriceForItem", 
    "_createCache", 
    "_createCacheClient", 
    "_damagedStateGroupEffectKindNames", 
    "_deduceNamesFromTankXmlPath", 
    "_defaultLocalReader", 
    "_descrByID", 
    "_extractNeededPrereqs", 
    "_findDescrByID", 
    "_g_boolMatInfoParams", 
    "_g_prices", 
    "_getAmmoForGun", 
    "_i", 
    "_itemGetters", 
    "_itemTypeNameMap", 
    "_joinCustomizationParams", 
    "_makeExtraNames", 
    "_name", 
    "_packIDAndDuration", 
    "_parseFloatArrList", 
    "_parseFloatList", 
    "_parseSectionList", 
    "_provideMultipleExtras", 
    "_readAODecals", 
    "_readAndRegisterDamageStickerTextureParams", 
    "_readArmor", 
    "_readArtefacts", 
    "_readAutoShootGun", 
    "_readAxleRiseParams", 
    "_readBrokenTrackLosses", 
    "_readBrokenWheelLosses", 
    "_readBurnout", 
    "_readCamouflage", 
    "_readCamouflageTilingSettings", 
    "_readCamouflageTilingType", 
    "_readCamouflageTilings", 
    "_readChassis", 
    "_readChassisEffectGroups", 
    "_readChassisLocals", 
    "_readClientAdjustmentFactors", 
    "_readClientAdjustmentSection", 
    "_readColor", 
    "_readColors", 
    "_readCommonConfig", 
    "_readComponents", 
    "_readCrew", 
    "_readCustomEffectGroups", 
    "_readCustomizableAreas", 
    "_readCustomization", 
    "_readDamageByStaticsChances", 
    "_readDamageStickers", 
    "_readDeviceTypes", 
    "_readDrivenJoints", 
    "_readEffectGroups", 
    "_readEngine", 
    "_readEngineLocal", 
    "_readExtraLocals", 
    "_readExtrasProtection", 
    "_readFakeGearBox", 
    "_readFakeTurretIndices", 
    "_readFuelTank", 
    "_readGun", 
    "_readGunBurst", 
    "_readGunClip", 
    "_readGunClipAutoreload", 
    "_readGunControllableReload", 
    "_readGunDualAccuracyParams", 
    "_readGunDualGunParams", 
    "_readGunLocals", 
    "_readGunPitchConstraints", 
    "_readGunPitchLimits", 
    "_readGunPitchLimitsSiege", 
    "_readGunShotDispersionFactors", 
    "_readGunTwinGunParams", 
    "_readHitTester", 
    "_readHull", 
    "_readHullAimingParams", 
    "_readHullVariants", 
    "_readIGRType", 
    "_readImpactParams", 
    "_readImpactParamsLocal", 
    "_readInstallableComponents", 
    "_readItemMechanicsParams", 
    "_readLevel", 
    "_readMaterials", 
    "_readMechanicSubtypes", 
    "_readMultiGun", 
    "_readMultiGunState", 
    "_readMuzzleBrake", 
    "_readNationVehiclesByNames", 
    "_readNations", 
    "_readOptDevsOverrides", 
    "_readPlayerEmblems", 
    "_readPlayerInscriptions", 
    "_readPostProgressionPricesOverrides", 
    "_readPrefabEffect", 
    "_readPriceForItem", 
    "_readPriceForOperation", 
    "_readPriceForProgressionLvl", 
    "_readPrimaryArmor", 
    "_readPrimaryArmorKinds", 
    "_readRadio", 
    "_readRecoilEffectGroups", 
    "_readReloadEffectGroups", 
    "_readRepaintParams", 
    "_readRocketAccelerationParams", 
    "_readSecondaryGunID", 
    "_readShell", 
    "_readShellLocal", 
    "_readShells", 
    "_readShootImpulses", 
    "_readShot", 
    "_readShotEffectGroups", 
    "_readShotEffects", 
    "_readShotLocal", 
    "_readSiegeModeParams", 
    "_readSteeringAngles", 
    "_readTags", 
    "_readTrackBreakMode", 
    "_readTrackPairs", 
    "_readTurret", 
    "_readTurretDetachmentEffects", 
    "_readTurretLocals", 
    "_readUnlocks", 
    "_readVehicleEffects", 
    "_readVehicleMechanics", 
    "_readVehicleRoles", 
    "_readXPhysics", 
    "_readXPhysicsClient", 
    "_readXPhysicsEditor", 
    "_readXPhysicsMode", 
    "_selectCrewExtras", 
    "_shellKinds", 
    "_splitVehicleCompactDescr"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.ApplyArea"
}

**Additional Topics:** Vehicles

### items.vehicles.CompositeVehicleDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CompositeVehicleDescriptor__installGun", 
    "currentDescr", 
    "defaultVehicleDescr", 
    "installComponent", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "onSiegeStateChanged", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "siegeVehicleDescr", 
    "vehicleMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor._CompositeVehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.currentDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.defaultVehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.vehicles.CompositeVehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.CompositeVehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.CompositeVehicleDescriptor.siegeVehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.CompositeVehicleDescriptor.vehicleMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.vehicles.CustomEffectsDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_CustomEffectsDescriptor__effects", 
    "create", 
    "destroy", 
    "effects", 
    "getActiveEffects", 
    "getDescriptor"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

**Additional Topics:** Visual Effects, Python API and Object Model, Vehicles, XML and Game Configuration

### items.vehicles.CustomEffectsDescriptor.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection, customDescriptors, xmlCtx, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.CustomEffectsDescriptor"
}

**Additional Topics:** Visual Effects, Python API and Object Model, Vehicles, XML and Game Configuration

### items.vehicles.DAMAGE_STICKERS_DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

damageStickersData

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### items.vehicles.ERROR_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.EXTENDED_VEHICLE_TYPE_ID_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.vehicles.FORCE_FINITE_SHELL_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

forceFinite

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicles.GunInstallationSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot.getPartSlotNameByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot.isMainInstallation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot.isMainInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.GunInstallationSlot.partSlotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.GunInstallationSlot"
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CLIENT_CAPSULE_TAG", 
    "CLIENT_MODEL_TAG", 
    "CRASHED_MODEL_TAG", 
    "NORMAL_MODEL_TAG", 
    "SERVER_MODEL_TAG", 
    "_HitTesterManager__createHitTester", 
    "activeHitTester", 
    "crashedModelHitTester", 
    "initHitTesters", 
    "loadHitTesters", 
    "modelHitTester", 
    "save", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager._HitTesterManager__createHitTester

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager.activeHitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager.crashedModelHitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicles.HitTesterManager.initHitTesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager.loadHitTesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager.modelHitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicles.HitTesterManager.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Vehicles

### items.vehicles.HitTesterManager.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.HitTesterManager"
}

**Additional Topics:** Vehicles

### items.vehicles.IS_COMMON_ENV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.vehicles.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.vehicles.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Vehicles

### items.vehicles.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### items.vehicles.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MultiGun(node, gunFire, position, shotOffset, shotPosition)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gunFire", 
    "node", 
    "position", 
    "shotOffset", 
    "shotPosition"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, XML and Game Configuration

### items.vehicles.MultiGun._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MultiGun object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MultiGun object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun.gunFire

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun.node

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles, XML and Game Configuration

### items.vehicles.MultiGun.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun.shotOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.MultiGun.shotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

**Additional Topics:** Vehicles

### items.vehicles.NUM_INSCRIPTION_COLORS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Vehicles

### items.vehicles.NUM_SHELLS_SLOTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicles.PostProgressionCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_featureIDs", 
    "_features", 
    "_modificationIDs", 
    "_modifications", 
    "_pairIDs", 
    "_pairs", 
    "_prices", 
    "_readItems", 
    "_readPrices", 
    "_treeIDs", 
    "_trees", 
    "actionToStorage", 
    "featureIDs", 
    "features", 
    "getAction", 
    "getChildActions", 
    "getModificationByName", 
    "modificationIDs", 
    "modifications", 
    "pairIDs", 
    "pairs", 
    "prices", 
    "treeIDs", 
    "trees"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache._readItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlPath, classObj, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache._readPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.featureIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.getChildActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.getModificationByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.modificationIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.pairIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.prices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.treeIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.PostProgressionCache.trees

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles.ReflectionMetaclass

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

**Additional Topics:** Python API and Object Model, Vehicles

### items.vehicles.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.ReflectionMetaclass"
}

**Additional Topics:** Python API and Object Model, Vehicles

### items.vehicles.STATIC_ATTR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

miscAttrs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### items.vehicles.ShootImpulseApplicationPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "SHOOT_POINT", 
    "VEHICLE_COM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_IDS_KEY", 
    "_checkRestrictions", 
    "_slotIDs", 
    "_slotsByType", 
    "checkLayoutCompatibility", 
    "getAmountForType", 
    "getSlotByIdxInItemType", 
    "getSlotIDsByType", 
    "slotIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage._checkRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage.checkLayoutCompatibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemLayout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage.getAmountForType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, *subItemTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage.getSlotByIdxInItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, inItemTypeIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage.getSlotIDsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

**Additional Topics:** Vehicles

### items.vehicles.SupplySlotsStorage.slotIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

**Additional Topics:** Vehicles

### items.vehicles.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.vehicles.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.VEHICLE_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicles.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### items.vehicles.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicles.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### items.vehicles.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### items.vehicles.VEH_SKILL_TREE_ID_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.vehicles.VehicleDescrType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleDescriptor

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

### items.vehicles.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Visual Effects, Python API and Object Model, Vehicle Physics and Movement

### items.vehicles.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.vehicles.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Client-Server Communication, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, Python API and Object Model

### items.vehicles.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.vehicles.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Detection and Visibility, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.vehicles.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.vehicles.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.vehicles.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.vehicles.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.vehicles.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, Python API and Object Model

### items.vehicles.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Customization, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, XML and Game Configuration

### items.vehicles.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleList__readVehicleList", 
    "getCategories", 
    "getIDsByName", 
    "getIDsByVehName", 
    "getLevelByTypeCompDescr", 
    "getList", 
    "getTypeCompDescrsByLevel", 
    "isVehicleExisting", 
    "isVehicleExistingByCD", 
    "isVehicleExistingByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList._VehicleList__readVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, section, xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.getCategories

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.getIDsByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.getIDsByVehName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.getLevelByTypeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.getTypeCompDescrsByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.isVehicleExisting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.isVehicleExistingByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleList.isVehicleExistingByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID, vehicleTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleList"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ANY", 
    "ctags", 
    "etags", 
    "fromString", 
    "match", 
    "matches", 
    "predicateAsSet", 
    "vtags"
  ], 
  "bases": [
    "items.vehicles.NoneVehicleSelector"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.ctags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.etags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vstr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.match

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.matches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.predicateAsSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleSelector.vtags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleSelector"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "_VehicleType____checkPartMatchingTags", 
    "_VehicleType__checkMatchingTags", 
    "_VehicleType__collectDefaultUnlocks", 
    "_VehicleType__convertAndValidateUnlocksDescrs", 
    "_VehicleType__getActionsFromRole", 
    "_VehicleType__getClassFromTags", 
    "_VehicleType__getRoleFromTags", 
    "_defEmblem", 
    "_defEmblems", 
    "_prereqs", 
    "actions", 
    "actionsGroup", 
    "armorMaxHealth", 
    "autounlockedItems", 
    "balanceByClass", 
    "balanceByComponentLevels", 
    "baseColorID", 
    "builtins", 
    "camouflage", 
    "chassis", 
    "classTag", 
    "clientAdjustmentFactors", 
    "collisionEffectVelocities", 
    "compactDescr", 
    "creditsFactor", 
    "crewRoles", 
    "crewXpFactor", 
    "currentReadingVeh", 
    "customRoleSlotOptions", 
    "customizationNationID", 
    "damageByStaticsChances", 
    "damageStickersLodDist", 
    "defaultPlayerEmblemID", 
    "description", 
    "devices", 
    "effects", 
    "eliteByProgression", 
    "emblemsAlpha", 
    "emblemsLodDist", 
    "engines", 
    "extras", 
    "extrasDict", 
    "extrasProtection", 
    "freeXpFactor", 
    "fuelTanks", 
    "getGuns", 
    "getVehicleClass", 
    "hasAutoSiegeMode", 
    "hasCharge", 
    "hasCustomDefaultCamouflage", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "healthBurnPerSec", 
    "healthBurnPerSecLossFraction", 
    "heavyCollisionEffectVelocities", 
    "hullAimingParams", 
    "hulls", 
    "i18nInfo", 
    "id", 
    "innationID", 
    "installableComponents", 
    "invisibility", 
    "invisibilityDeltas", 
    "isCollectorVehicle", 
    "isCustomizationLocked", 
    "isDualgunVehicleType", 
    "isEliteByDefault", 
    "isEquipmentLocked", 
    "isOptionalDevicesLocked", 
    "isPremium", 
    "isRestoredWithStyle", 
    "isRotationStill", 
    "isWheeledVehicle", 
    "level", 
    "longDescriptionSpecial", 
    "mechanicsParams", 
    "mode", 
    "name", 
    "nationChangeGroupId", 
    "optDevsOverrides", 
    "overmatchMechanicsVer", 
    "postProgressionPricesOverrides", 
    "postProgressionTree", 
    "prefabs", 
    "premiumVehicleXPFactor", 
    "progressionDecalsOnly", 
    "radios", 
    "repaintParameters", 
    "repairCost", 
    "retrieveSectionToSave", 
    "rocketAccelerationParams", 
    "role", 
    "rollerExtras", 
    "saveCustomization", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "shouldStopEngineOnSiegeSwitch", 
    "siegeDeviceName", 
    "siegeModeParams", 
    "speedLimits", 
    "supplySlots", 
    "tags", 
    "tankmen", 
    "turrets", 
    "unlocks", 
    "unlocksDescrs", 
    "update", 
    "useHullZOffset", 
    "useHullZSize", 
    "userString", 
    "visualScript", 
    "xpFactor", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType._VehicleType____checkPartMatchingTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType._VehicleType__checkMatchingTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType._VehicleType__collectDefaultUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType._VehicleType__convertAndValidateUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srcList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Security and Validation, Vehicles

### items.vehicles.VehicleType._VehicleType__getActionsFromRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType._VehicleType__getClassFromTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType._VehicleType__getRoleFromTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.getGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.getVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.isCustomizationLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### items.vehicles.VehicleType.isEliteByDefault

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.isRestoredWithStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicle Customization, Store and Purchases, Vehicles

### items.vehicles.VehicleType.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.progressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Vehicles

### items.vehicles.VehicleType.retrieveSectionToSave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### items.vehicles.VehicleType.saveCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### items.vehicles.VehicleType.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.shortUserString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.shouldStopEngineOnSiegeSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.siegeDeviceName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.VehicleType.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

**Additional Topics:** Vehicles

### items.vehicles.WGPickleSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.WGPickleSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.WGPickleSerializer"
}

**Additional Topics:** Vehicles

### items.vehicles.WGPickleSerializer.rollbackSideEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.WGPickleSerializer"
}

**Additional Topics:** Visual Effects, Vehicles

### items.vehicles.WGPickleSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.WGPickleSerializer"
}

**Additional Topics:** Vehicles

### items.vehicles._CHASSIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._CUSTOMIZATION_EPOCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1306886400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### items.vehicles._CUSTOMIZATION_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/customization/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, File System and Packages, Hangar and Garage, Vehicles

### items.vehicles._DEFAULT_HEALTH_BURN_PER_SEC_LOSS_FRACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0875

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicles._EQUIPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.vehicles._GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.vehicles._SHELL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicles._TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.vehicles._defaultLocalReader

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._descrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrList, id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._g_prices

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Vehicles

### items.vehicles._joinCustomizationParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, commonDescr, customDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### items.vehicles._packIDAndDuration

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._parseFloatList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, sec, floatList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._provideMultipleExtras

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readArmor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Vehicles

### items.vehicles._readArtefacts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readAutoShootGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readBrokenTrackLosses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._readCamouflageTilingSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Resources and Configuration, Vehicles

### items.vehicles._readChassisLocals

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._readClientAdjustmentSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicles, XML and Game Configuration

### items.vehicles._readColor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, sectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath, reader, nationID, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### items.vehicles._readDamageByStaticsChances

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicles._readDrivenJoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readEngineLocal

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readExtraLocals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehType, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readFakeGearBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readFakeTurretIndices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, numTurrets)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicles._readGunBurst

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readGunControllableReload

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readGunPitchConstraints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readGunPitchLimitsSiege

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readHitTester

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readHullAimingParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Vehicles

### items.vehicles._readHullVariants

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, defHull, chassis, turrets)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readImpactParamsLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, paramName, originalParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readMechanicSubtypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath, mechanicSection, mechanicName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readMultiGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readMuzzleBrake

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readNationVehiclesByNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, sectionName, defNationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readPlayerInscriptions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, priceFactors, notInShops, idsRange)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Vehicles

### items.vehicles._readPriceForOperation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, opType, opKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Vehicles

### items.vehicles._readPriceForProgressionLvl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr, lvls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### items.vehicles._readPrimaryArmor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, materials)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Vehicles

### items.vehicles._readRecoilEffectGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Vehicles

### items.vehicles._readSecondaryGunID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readShot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readSiegeModeParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicles._readSteeringAngles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readTrackPairs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._readTurretDetachmentEffects

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### items.vehicles._readVehicleEffects

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Vehicles

### items.vehicles._readVehicleMechanics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readVehicleRoles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._readXPhysics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._readXPhysicsMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, sec, subsectionName, type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles, Vehicle Physics and Movement

### items.vehicles._summPriceDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, priceAdd, priceSub)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._tryParseFloatList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, sec, nameList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._validateBrokenTrackLosses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation, Vehicles, Vehicle Physics and Movement

### items.vehicles._validateMinMaxPitchLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (firstLimit, secondLimit, isGreater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation, Vehicles

### items.vehicles._writeAODecals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (decalsList, section, secname)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Vehicles

### items.vehicles._writeGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section, sharedSections, materialData, parentName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._writeGunPitchLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pitchLimits, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._writeHitTester

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hitTesterManager, xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._writeSecondaryGunPrefabs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles._writeTurret

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section, sharedSections, materialData, parentName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicles._xphysicsParseChassisClient

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, sec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Vehicles

### items.vehicles._xphysicsParseEngine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, sec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._xphysicsParseGround

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, sec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicles._xphysicsParseWheeledChassis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (type, ctx, sec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, Vehicles

### items.vehicles.cachedFloatTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.cos

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cos(x)

Return the cosine of x (measured in radians).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.defaultVehicleAttributeFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, XML and Game Configuration

### items.vehicles.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### items.vehicles.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.defaultdict"
}

**Additional Topics:** Vehicles

### items.vehicles.getActiveModifications

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.getDirectionAndFormFactorTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.getEquipmentByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.getPriceForItemDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.getRolesActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.getUnlocksSources

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.getVehicleClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.init

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.isShellSuitableForGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellCompactDescr, gunDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicles.isnan

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

isnan(x) -> bool

Check if float x is not a number (NaN).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.lru_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxsize=100, typed=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.makeCompactDescrBy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.onCollectAttributes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, XML and Game Configuration

### items.vehicles.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.partial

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

### items.vehicles.pi

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.14159265359

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### items.vehicles.readKpi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.readModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.reinstallOptionalDevices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, newDevices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.vehicles.reload

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (full=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.selectBestHull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hulls, turretIDs, chassisID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.stripCustomizationFromVehicleCompactDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### items.vehicles.stripPrivateInfoFromVehicleCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicles.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### items.vehicles.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicles.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicles.zip"
}

**Additional Topics:** Vehicles

## Relationships

- items.vehicles.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles - **IMPORTS** -> items.components.chassis_components (Runtime module namespace reference)
- items.vehicles.HitTesterManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.HitTesterManager - **DECLARES_METHOD** -> items.vehicles.HitTesterManager._HitTesterManager__createHitTester (Runtime class dictionary)
- items.vehicles.HitTesterManager - **DECLARES_METHOD** -> items.vehicles.HitTesterManager.setStatus (Runtime class dictionary)
- items.vehicles.HitTesterManager - **DECLARES_METHOD** -> items.vehicles.HitTesterManager.loadHitTesters (Runtime class dictionary)
- items.vehicles.HitTesterManager - **DECLARES_METHOD** -> items.vehicles.HitTesterManager.initHitTesters (Runtime class dictionary)
- items.vehicles.HitTesterManager - **DECLARES_PROPERTY** -> items.vehicles.HitTesterManager.activeHitTester (Runtime property descriptor)
- items.vehicles.HitTesterManager - **DECLARES_PROPERTY** -> items.vehicles.HitTesterManager.crashedModelHitTester (Runtime property descriptor)
- items.vehicles.HitTesterManager - **DECLARES_PROPERTY** -> items.vehicles.HitTesterManager.modelHitTester (Runtime property descriptor)
- items.vehicles.HitTesterManager - **DECLARES_METHOD** -> items.vehicles.HitTesterManager.save (Runtime class dictionary)
- items.vehicles.VehicleSelector - **INHERITS** -> items.vehicles.NoneVehicleSelector (Runtime class __bases__)
- items.vehicles.VehicleSelector - **DECLARES_METHOD** -> items.vehicles.VehicleSelector.matches (Runtime class dictionary)
- items.vehicles.VehicleSelector - **DECLARES_METHOD** -> items.vehicles.VehicleSelector.fromString (Runtime class dictionary)
- items.vehicles.VehicleSelector - **DECLARES_METHOD** -> items.vehicles.VehicleSelector.predicateAsSet (Runtime class dictionary)
- items.vehicles.VehicleSelector - **DECLARES_PROPERTY** -> items.vehicles.VehicleSelector.etags (Runtime property descriptor)
- items.vehicles.VehicleSelector - **DECLARES_PROPERTY** -> items.vehicles.VehicleSelector.ctags (Runtime property descriptor)
- items.vehicles.VehicleSelector - **DECLARES_PROPERTY** -> items.vehicles.VehicleSelector.vtags (Runtime property descriptor)
- items.vehicles.VehicleSelector - **DECLARES_METHOD** -> items.vehicles.VehicleSelector.match (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.readers.sound_readers (Runtime module namespace reference)
- items.vehicles.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.ApplyArea - **DECLARES_METHOD** -> items.vehicles.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.vehicles.GunInstallationSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.GunInstallationSlot - **DECLARES_PROPERTY** -> items.vehicles.GunInstallationSlot.partSlotName (Runtime property descriptor)
- items.vehicles.GunInstallationSlot - **DECLARES_PROPERTY** -> items.vehicles.GunInstallationSlot.objectSlots (Runtime property descriptor)
- items.vehicles.GunInstallationSlot - **DECLARES_METHOD** -> items.vehicles.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- items.vehicles.GunInstallationSlot - **DECLARES_METHOD** -> items.vehicles.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- items.vehicles.GunInstallationSlot - **DECLARES_METHOD** -> items.vehicles.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- items.vehicles.GunInstallationSlot - **DECLARES_METHOD** -> items.vehicles.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- items.vehicles.GunInstallationSlot - **DECLARES_METHOD** -> items.vehicles.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> nation_change (Runtime module namespace reference)
- items.vehicles.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.vehicles.defaultdict - **DECLARES_METHOD** -> items.vehicles.defaultdict.copy (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.writers.gun_writers (Runtime module namespace reference)
- items.vehicles.PostProgressionCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.features (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.pairIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.trees (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.modificationIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.prices (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.pairs (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.featureIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_METHOD** -> items.vehicles.PostProgressionCache.getModificationByName (Runtime class dictionary)
- items.vehicles.PostProgressionCache - **DECLARES_METHOD** -> items.vehicles.PostProgressionCache._readPrices (Runtime class dictionary)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.modifications (Runtime property descriptor)
- items.vehicles.PostProgressionCache - **DECLARES_METHOD** -> items.vehicles.PostProgressionCache.getAction (Runtime class dictionary)
- items.vehicles.PostProgressionCache - **DECLARES_METHOD** -> items.vehicles.PostProgressionCache.getChildActions (Runtime class dictionary)
- items.vehicles.PostProgressionCache - **DECLARES_METHOD** -> items.vehicles.PostProgressionCache._readItems (Runtime class dictionary)
- items.vehicles.PostProgressionCache - **DECLARES_PROPERTY** -> items.vehicles.PostProgressionCache.treeIDs (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor._CompositeVehicleDescriptor__installGun (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.CompositeVehicleDescriptor.vehicleMode (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.installTurret (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.installComponent (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.installModifications (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.CompositeVehicleDescriptor.defaultVehicleDescr (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.CompositeVehicleDescriptor.currentDescr (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.CompositeVehicleDescriptor.siegeVehicleDescr (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.CompositeVehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.SupplySlotsStorage - **DECLARES_METHOD** -> items.vehicles.SupplySlotsStorage.getSlotByIdxInItemType (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage - **DECLARES_METHOD** -> items.vehicles.SupplySlotsStorage._checkRestrictions (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage - **DECLARES_METHOD** -> items.vehicles.SupplySlotsStorage.checkLayoutCompatibility (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage - **DECLARES_METHOD** -> items.vehicles.SupplySlotsStorage.getAmountForType (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage - **DECLARES_PROPERTY** -> items.vehicles.SupplySlotsStorage.slotIDs (Runtime property descriptor)
- items.vehicles.SupplySlotsStorage - **DECLARES_METHOD** -> items.vehicles.SupplySlotsStorage.getSlotIDsByType (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> CustomEffect (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- items.vehicles.VehicleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType.getGuns (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.siegeDeviceName (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType.getVehicleClass (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType__collectDefaultUnlocks (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.shouldStopEngineOnSiegeSwitch (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.shortUserString (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType__getClassFromTags (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.longDescriptionSpecial (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.isCustomizationLocked (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.shortDescriptionSpecial (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType.retrieveSectionToSave (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.progressionDecalsOnly (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.isRestoredWithStyle (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.isEliteByDefault (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.isEquipmentLocked (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.userString (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType__getRoleFromTags (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType__convertAndValidateUnlocksDescrs (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType____checkPartMatchingTags (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType__getActionsFromRole (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.description (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType.update (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType._VehicleType__checkMatchingTags (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.isOptionalDevicesLocked (Runtime property descriptor)
- items.vehicles.VehicleType - **DECLARES_METHOD** -> items.vehicles.VehicleType.saveCustomization (Runtime class dictionary)
- items.vehicles.VehicleType - **DECLARES_PROPERTY** -> items.vehicles.VehicleType.innationID (Runtime property descriptor)
- items.vehicles.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.ReflectionMetaclass - **DECLARES_METHOD** -> items.vehicles.ReflectionMetaclass.mro (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.readers.gun_readers (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> items (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> itertools (Runtime module namespace reference)
- items.vehicles.VehicleList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.getLevelByTypeCompDescr (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.getIDsByName (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.getList (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.getCategories (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.isVehicleExisting (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList._VehicleList__readVehicleList (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.getTypeCompDescrsByLevel (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.getIDsByVehName (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.isVehicleExistingByType (Runtime class dictionary)
- items.vehicles.VehicleList - **DECLARES_METHOD** -> items.vehicles.VehicleList.isVehicleExistingByCD (Runtime class dictionary)
- items.vehicles.ShootImpulseApplicationPoint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)
- items.vehicles.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> items.vehicles.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- items.vehicles.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> items.vehicles.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- items.vehicles.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> items.vehicles.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installTurret (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasBurst (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getShot (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.maxHealth (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installComponent (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.modifications (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.objectSlots (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getCost (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installModifications (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.role (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.hasTag (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.prerequisites (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.getDevices (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- items.vehicles.VehicleDescriptor - **DECLARES_METHOD** -> items.vehicles.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor - **DECLARES_PROPERTY** -> items.vehicles.VehicleDescriptor.hasCharge (Runtime property descriptor)
- items.vehicles - **IMPORTS** -> items.vehicle_items (Runtime module namespace reference)
- items.vehicles.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.zip - **DECLARES_METHOD** -> items.vehicles.zip.next (Runtime class dictionary)
- items.vehicles.WGPickleSerializer - **INHERITS** -> persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- items.vehicles.WGPickleSerializer - **DECLARES_METHOD** -> items.vehicles.WGPickleSerializer.deserialize (Runtime class dictionary)
- items.vehicles.WGPickleSerializer - **DECLARES_METHOD** -> items.vehicles.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- items.vehicles.WGPickleSerializer - **DECLARES_METHOD** -> items.vehicles.WGPickleSerializer.serialize (Runtime class dictionary)
- items.vehicles.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.MultiGun - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.MultiGun - **DECLARES_PROPERTY** -> items.vehicles.MultiGun.node (Runtime property descriptor)
- items.vehicles.MultiGun - **DECLARES_METHOD** -> items.vehicles.MultiGun._make (Runtime class dictionary)
- items.vehicles.MultiGun - **DECLARES_METHOD** -> items.vehicles.MultiGun._replace (Runtime class dictionary)
- items.vehicles.MultiGun - **DECLARES_METHOD** -> items.vehicles.MultiGun._asdict (Runtime class dictionary)
- items.vehicles.MultiGun - **DECLARES_PROPERTY** -> items.vehicles.MultiGun.gunFire (Runtime property descriptor)
- items.vehicles.MultiGun - **DECLARES_PROPERTY** -> items.vehicles.MultiGun.shotOffset (Runtime property descriptor)
- items.vehicles.MultiGun - **DECLARES_PROPERTY** -> items.vehicles.MultiGun.shotPosition (Runtime property descriptor)
- items.vehicles.MultiGun - **DECLARES_PROPERTY** -> items.vehicles.MultiGun.position (Runtime property descriptor)
- items.vehicles - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- items.vehicles.CustomEffectsDescriptor - **INHERITS** -> CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- items.vehicles.CustomEffectsDescriptor - **DECLARES_METHOD** -> items.vehicles.CustomEffectsDescriptor.getDescriptor (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor - **DECLARES_METHOD** -> items.vehicles.CustomEffectsDescriptor.create (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor - **DECLARES_METHOD** -> items.vehicles.CustomEffectsDescriptor.getActiveEffects (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor - **DECLARES_PROPERTY** -> items.vehicles.CustomEffectsDescriptor.effects (Runtime property descriptor)
- items.vehicles.CustomEffectsDescriptor - **DECLARES_METHOD** -> items.vehicles.CustomEffectsDescriptor.destroy (Runtime class dictionary)
- items.vehicles.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.PrefabEffects - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.PrefabEffects - **DECLARES_PROPERTY** -> items.vehicles.PrefabEffects.shot (Runtime property descriptor)
- items.vehicles.PrefabEffects - **DECLARES_METHOD** -> items.vehicles.PrefabEffects._make (Runtime class dictionary)
- items.vehicles.PrefabEffects - **DECLARES_PROPERTY** -> items.vehicles.PrefabEffects.gun (Runtime property descriptor)
- items.vehicles.PrefabEffects - **DECLARES_PROPERTY** -> items.vehicles.PrefabEffects.decals (Runtime property descriptor)
- items.vehicles.PrefabEffects - **DECLARES_METHOD** -> items.vehicles.PrefabEffects._replace (Runtime class dictionary)
- items.vehicles.PrefabEffects - **DECLARES_METHOD** -> items.vehicles.PrefabEffects._asdict (Runtime class dictionary)
- items.vehicles.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.NoneVehicleSelector - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.vehicles.NoneVehicleSelector - **DECLARES_METHOD** -> items.vehicles.NoneVehicleSelector.matches (Runtime class dictionary)
- items.vehicles.NoneVehicleSelector - **DECLARES_METHOD** -> items.vehicles.NoneVehicleSelector.match (Runtime class dictionary)
- items.vehicles.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.set (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.flatDistTo (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.distTo (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.pitch (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.distSqrTo (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.cross2D (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.scale (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.angle (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.setVector (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.yaw (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.getVector (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.isZero (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.lengthSquared (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.tuple (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.normalise (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.setPitchYaw (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.isReference (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.z (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.list (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.signedAngle (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.length (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.y (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_PROPERTY** -> items.vehicles.Vector3.x (Runtime property descriptor)
- items.vehicles.Vector3 - **DECLARES_METHOD** -> items.vehicles.Vector3.dot (Runtime class dictionary)
- items.vehicles.SupplySlotsStorageCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.SupplySlotsStorageCache - **DECLARES_METHOD** -> items.vehicles.SupplySlotsStorageCache.getStorage (Runtime class dictionary)
- items.vehicles.ModifiersContext - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- items.vehicles.ModifiersContext - **DECLARES_PROPERTY** -> items.vehicles.ModifiersContext.modificationCtx (Runtime property descriptor)
- items.vehicles.ModifiersContext - **DECLARES_PROPERTY** -> items.vehicles.ModifiersContext.modifiers (Runtime property descriptor)
- items.vehicles.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.vehicles.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.vehicles.Dict - **DECLARES_METHOD** -> items.vehicles.Dict._gorg (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.writers.chassis_writers (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.vehicles.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.vehicles.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.vehicles.List - **DECLARES_METHOD** -> items.vehicles.List._gorg (Runtime class dictionary)
- items.vehicles - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.vehicles.ProjectionDecalMatchingTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.vehicles.HighExplosiveImpact - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- items.vehicles.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.get (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.domain (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers._initFromConfig (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.getConstantsModification (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.getVehicleModification (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.retrieveDescr (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.id (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.haveScope (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.descr (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers._initFromDescr (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.haveDomain (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.scope (Runtime class dictionary)
- items.vehicles.BattleModifiers - **DECLARES_METHOD** -> items.vehicles.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- items.vehicles._ITEM_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.Generator - **INHERITS** -> typing.Iterator (Runtime class __bases__)
- items.vehicles.Generator - **DECLARES_METHOD** -> items.vehicles.Generator._gorg (Runtime class dictionary)
- items.vehicles.SelectorDescFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.SelectorDescFactory - **DECLARES_METHOD** -> items.vehicles.SelectorDescFactory.readEffectLists (Runtime class dictionary)
- items.vehicles.SelectorDescFactory - **DECLARES_METHOD** -> items.vehicles.SelectorDescFactory.initFactory (Runtime class dictionary)
- items.vehicles.SelectorDescFactory - **DECLARES_METHOD** -> items.vehicles.SelectorDescFactory.create (Runtime class dictionary)
- items.vehicles.SelectorDescFactory - **DECLARES_METHOD** -> items.vehicles.SelectorDescFactory.readNodes (Runtime class dictionary)
- items.vehicles.SelectorDescFactory - **DECLARES_METHOD** -> items.vehicles.SelectorDescFactory.releseFactory (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> struct (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> items.writers.sound_writers (Runtime module namespace reference)
- items.vehicles.HighExplosiveImpactParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles - **IMPORTS** -> items.common_extras (Runtime module namespace reference)
- items.vehicles.VehicleValue - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.VehicleValue - **DECLARES_PROPERTY** -> items.vehicles.VehicleValue.compact_descriptor (Runtime property descriptor)
- items.vehicles.VehicleValue - **DECLARES_METHOD** -> items.vehicles.VehicleValue._make (Runtime class dictionary)
- items.vehicles.VehicleValue - **DECLARES_METHOD** -> items.vehicles.VehicleValue._replace (Runtime class dictionary)
- items.vehicles.VehicleValue - **DECLARES_METHOD** -> items.vehicles.VehicleValue._asdict (Runtime class dictionary)
- items.vehicles.VehicleValue - **DECLARES_PROPERTY** -> items.vehicles.VehicleValue.vehicle_name (Runtime property descriptor)
- items.vehicles.VehicleValue - **DECLARES_PROPERTY** -> items.vehicles.VehicleValue.ctx (Runtime property descriptor)
- items.vehicles.VehicleValue - **DECLARES_PROPERTY** -> items.vehicles.VehicleValue.subsection (Runtime property descriptor)
- items.vehicles.VehiclePartName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.VehiclePartName - **DECLARES_METHOD** -> items.vehicles.VehiclePartName.getName (Runtime class dictionary)
- items.vehicles.VehiclePartName - **DECLARES_METHOD** -> items.vehicles.VehiclePartName.getIdx (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- items.vehicles.TrackBreakMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- items.vehicles.TrackBreakMode - **DECLARES_METHOD** -> items.vehicles.TrackBreakMode._member_type_ (Runtime class dictionary)
- items.vehicles._CacheSerializer - **INHERITS** -> persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- items.vehicles._CacheSerializer - **DECLARES_METHOD** -> items.vehicles._CacheSerializer.deserialize (Runtime class dictionary)
- items.vehicles._CacheSerializer - **DECLARES_METHOD** -> items.vehicles._CacheSerializer._validate (Runtime class dictionary)
- items.vehicles._CacheSerializer - **DECLARES_METHOD** -> items.vehicles._CacheSerializer.rollbackSideEffects (Runtime class dictionary)
- items.vehicles._CacheSerializer - **DECLARES_METHOD** -> items.vehicles._CacheSerializer.serialize (Runtime class dictionary)
- items.vehicles.ExhaustEffectDescriptor - **INHERITS** -> CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- items.vehicles.ExhaustEffectDescriptor - **DECLARES_METHOD** -> items.vehicles.ExhaustEffectDescriptor.getActiveEffects (Runtime class dictionary)
- items.vehicles.ExhaustEffectDescriptor - **DECLARES_PROPERTY** -> items.vehicles.ExhaustEffectDescriptor.descriptors (Runtime property descriptor)
- items.vehicles.ExhaustEffectDescriptor - **DECLARES_METHOD** -> items.vehicles.ExhaustEffectDescriptor.create (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.vehicles.CamouflageTilingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles - **IMPORTS** -> ReloadEffect (Runtime module namespace reference)
- items.vehicles.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- items.vehicles.MultiGunInstance - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.MultiGunInstance - **DECLARES_PROPERTY** -> items.vehicles.MultiGunInstance.node (Runtime property descriptor)
- items.vehicles.MultiGunInstance - **DECLARES_METHOD** -> items.vehicles.MultiGunInstance._make (Runtime class dictionary)
- items.vehicles.MultiGunInstance - **DECLARES_METHOD** -> items.vehicles.MultiGunInstance._replace (Runtime class dictionary)
- items.vehicles.MultiGunInstance - **DECLARES_METHOD** -> items.vehicles.MultiGunInstance._asdict (Runtime class dictionary)
- items.vehicles.MultiGunInstance - **DECLARES_PROPERTY** -> items.vehicles.MultiGunInstance.gunFire (Runtime property descriptor)
- items.vehicles.MultiGunInstance - **DECLARES_PROPERTY** -> items.vehicles.MultiGunInstance.shotOffset (Runtime property descriptor)
- items.vehicles.MultiGunInstance - **DECLARES_PROPERTY** -> items.vehicles.MultiGunInstance.shotPosition (Runtime property descriptor)
- items.vehicles.MultiGunInstance - **DECLARES_PROPERTY** -> items.vehicles.MultiGunInstance.position (Runtime property descriptor)
- items.vehicles.VehicleComponents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles - **IMPORTS** -> items.writers.shared_writers (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> os (Runtime module namespace reference)
- items.vehicles.ItemsPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices._tuplePrice (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.get (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.update (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.hasPriceIn (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.tryGetPrice (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.copy (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.getPrices (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.items (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.intersect (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.override (Runtime class dictionary)
- items.vehicles.ItemsPrices - **DECLARES_METHOD** -> items.vehicles.ItemsPrices.getPrice (Runtime class dictionary)
- items.vehicles.Cache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.radios (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.shotEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache._Cache__readNation (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.gunIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.commonConfig (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.customization20 (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.getEquipmentByName (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.engines (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.shells (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.getVehicles (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.damageStickers (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.moduleKind (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache._Cache__getList (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache._gunReloadEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.supplySlotsStorage (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.fuelTanks (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.vehicle (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.shellIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.playerEmblems (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.clearPrereqs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.equipmentIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.getCamouflageBonusDelta (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.equipments (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.shotEffectsNames (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.engineIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache._Cache__loadOptionalDevices (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.optionalDevices (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.equipmentCDsByTags (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.roles (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache._vehicleEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.supplySlots (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.optionalDeviceIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.requestOncePrereqs (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.customization (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache._gunRecoilEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.shotEffectsIndexes (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.postProgression (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.defaultPrefabEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.radioIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache._turretDetachmentEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.getGunRecoilEffects (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.exhaustEffect (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.vehicleMechanics (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.guns (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.fuelTankIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.gunEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.prefabEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.chassis (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.turretIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.getVehicleEffect (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.turrets (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.chassisIDs (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache.getOptionalDeviceByName (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_METHOD** -> items.vehicles.Cache._readModulesLists (Runtime class dictionary)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache.exhaustEffects (Runtime property descriptor)
- items.vehicles.Cache - **DECLARES_PROPERTY** -> items.vehicles.Cache._customEffects (Runtime property descriptor)
- items.vehicles - **IMPORTS** -> items.readers.shared_readers (Runtime module namespace reference)
- items.vehicles.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.Tuple - **DECLARES_METHOD** -> items.vehicles.Tuple._gorg (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.components.shell_components (Runtime module namespace reference)
- items.vehicles.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.long - **DECLARES_METHOD** -> items.vehicles.long.conjugate (Runtime class dictionary)
- items.vehicles.long - **DECLARES_METHOD** -> items.vehicles.long.bit_length (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> typing (Runtime module namespace reference)
- items.vehicles.DefaultDict - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- items.vehicles.DefaultDict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.vehicles.DefaultDict - **DECLARES_METHOD** -> items.vehicles.DefaultDict._gorg (Runtime class dictionary)
- items.vehicles.BoundingBoxManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.BoundingBoxManager - **DECLARES_PROPERTY** -> items.vehicles.BoundingBoxManager.activeBBox (Runtime property descriptor)
- items.vehicles.BoundingBoxManager - **DECLARES_PROPERTY** -> items.vehicles.BoundingBoxManager.normalBBox (Runtime property descriptor)
- items.vehicles.BoundingBoxManager - **DECLARES_PROPERTY** -> items.vehicles.BoundingBoxManager.crashedBBox (Runtime property descriptor)
- items.vehicles.BoundingBoxManager - **DECLARES_METHOD** -> items.vehicles.BoundingBoxManager.setStatus (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> copy (Runtime module namespace reference)
- items.vehicles.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- items.vehicles.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- items.vehicles.Set - **DECLARES_METHOD** -> items.vehicles.Set._gorg (Runtime class dictionary)
- items.vehicles.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.ResMgr - **DECLARES_METHOD** -> items.vehicles.ResMgr.isInCache (Runtime class dictionary)
- items.vehicles.ResMgr - **DECLARES_METHOD** -> items.vehicles.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.vehicles.ResMgr - **DECLARES_METHOD** -> items.vehicles.ResMgr.openSection (Runtime class dictionary)
- items.vehicles.ResMgr - **DECLARES_METHOD** -> items.vehicles.ResMgr.purge (Runtime class dictionary)
- items.vehicles.ResMgr - **DECLARES_METHOD** -> items.vehicles.ResMgr.addToCache (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> nations (Runtime module namespace reference)
- items.vehicles - **IMPORTS** -> items.components.gun_components (Runtime module namespace reference)
- items.vehicles.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.set (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.flatDistTo (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_PROPERTY** -> items.vehicles.Vector2.y (Runtime property descriptor)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.tuple (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_PROPERTY** -> items.vehicles.Vector2.length (Runtime property descriptor)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.normalise (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_PROPERTY** -> items.vehicles.Vector2.lengthSquared (Runtime property descriptor)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.distSqrTo (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.distTo (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_PROPERTY** -> items.vehicles.Vector2.x (Runtime property descriptor)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.angle (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_PROPERTY** -> items.vehicles.Vector2.isReference (Runtime property descriptor)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.cross2D (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.getVector (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.scale (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.setVector (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.list (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.setPitchYaw (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.signedAngle (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.flatDistSqrTo (Runtime class dictionary)
- items.vehicles.Vector2 - **DECLARES_METHOD** -> items.vehicles.Vector2.dot (Runtime class dictionary)
- items.vehicles.EnhancementItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.EnhancementItem - **DECLARES_METHOD** -> items.vehicles.EnhancementItem.getOpIndex (Runtime class dictionary)
- items.vehicles.EnhancementItem - **DECLARES_METHOD** -> items.vehicles.EnhancementItem.applyFactor (Runtime class dictionary)
- items.vehicles.EnhancementItem - **DECLARES_METHOD** -> items.vehicles.EnhancementItem.getOpName (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.readers.prefab_effects_readers (Runtime module namespace reference)
- items.vehicles.BurnoutAnimationConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.BurnoutAnimationConfig - **DECLARES_PROPERTY** -> items.vehicles.BurnoutAnimationConfig.accumImpulseMag (Runtime property descriptor)
- items.vehicles.BurnoutAnimationConfig - **DECLARES_METHOD** -> items.vehicles.BurnoutAnimationConfig._make (Runtime class dictionary)
- items.vehicles.BurnoutAnimationConfig - **DECLARES_METHOD** -> items.vehicles.BurnoutAnimationConfig._replace (Runtime class dictionary)
- items.vehicles.BurnoutAnimationConfig - **DECLARES_METHOD** -> items.vehicles.BurnoutAnimationConfig._asdict (Runtime class dictionary)
- items.vehicles.BurnoutAnimationConfig - **DECLARES_PROPERTY** -> items.vehicles.BurnoutAnimationConfig.timeToAccumImpulse (Runtime property descriptor)
- items.vehicles.BurnoutAnimationConfig - **DECLARES_PROPERTY** -> items.vehicles.BurnoutAnimationConfig.dischargeImpulseMag (Runtime property descriptor)
- items.vehicles.LevelsFactor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.LevelsFactor - **DECLARES_METHOD** -> items.vehicles.LevelsFactor.applyLevelToAttrsDict (Runtime class dictionary)
- items.vehicles.LevelsFactor - **DECLARES_METHOD** -> items.vehicles.LevelsFactor.readTypelessLevelsFactor (Runtime class dictionary)
- items.vehicles.LevelsFactor - **DECLARES_METHOD** -> items.vehicles.LevelsFactor.getActiveValue (Runtime class dictionary)
- items.vehicles.LevelsFactor - **DECLARES_METHOD** -> items.vehicles.LevelsFactor.readLevelsFactor (Runtime class dictionary)
- items.vehicles.LevelsFactor - **DECLARES_METHOD** -> items.vehicles.LevelsFactor._readFactorValues (Runtime class dictionary)
- items.vehicles - **IMPORTS** -> items.readers.chassis_readers (Runtime module namespace reference)
- items.vehicles - **EXPOSES_RUNTIME_INSTANCE** -> items.vehicles.VehicleList (Instance found in module global namespace)
- items.vehicles - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- items.vehicles.ModuleKind - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles.FrozenSet - **INHERITS** -> __builtin__.frozenset (Runtime class __bases__)
- items.vehicles.FrozenSet - **INHERITS** -> typing.AbstractSet (Runtime class __bases__)
- items.vehicles.FrozenSet - **DECLARES_METHOD** -> items.vehicles.FrozenSet._gorg (Runtime class dictionary)
- items.vehicles.EmblemSlot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.emblemId (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_METHOD** -> items.vehicles.EmblemSlot._make (Runtime class dictionary)
- items.vehicles.EmblemSlot - **DECLARES_METHOD** -> items.vehicles.EmblemSlot._replace (Runtime class dictionary)
- items.vehicles.EmblemSlot - **DECLARES_METHOD** -> items.vehicles.EmblemSlot._asdict (Runtime class dictionary)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.isUVProportional (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.size (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.rayStart (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.isMirrored (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.rayUp (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.type (Runtime property descriptor)
- items.vehicles.EmblemSlot - **DECLARES_PROPERTY** -> items.vehicles.EmblemSlot.rayEnd (Runtime property descriptor)
- items.vehicles - **IMPORTS** -> helpers.EffectsList (Runtime module namespace reference)
- items.vehicles.RandomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicles - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)