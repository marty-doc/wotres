# gui.shared.items_parameters.bonus_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.bonus_helper
- **Objects:** 202
- **Updated:** 2026-12-02 11:17:01

## Objects

### gui.shared.items_parameters.bonus_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/bonus_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BonusExtractor", 
    "BonusTypes", 
    "CONDITIONAL_BONUSES", 
    "CREW_MASTERY_BONUSES", 
    "EXTRAS_CAMOUFLAGE", 
    "EasyTankEquipBonusExtractor", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "KPI", 
    "PostProgressionBonusExtractor", 
    "SeasonType", 
    "TankSetupBonusExtractor", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "VehicleParams", 
    "_BonusSorter", 
    "_CustomizedVehicleParams", 
    "_NOT_STACK_BONUSES", 
    "_PARTIALLY_SITUATIONAL_BONUSES", 
    "_SITUATIONAL_BONUSES", 
    "_VEHICLE_MODIFIERS", 
    "_VEHICLE_RESTRICTION_BONUSES", 
    "_loaderMagMasteryValidator", 
    "_loaderSecondChanceValidator", 
    "_removeBattleBoosterModifier", 
    "_removeCamouflageModifier", 
    "_removeEquipmentModifier", 
    "_removeOptionalDeviceModifier", 
    "_removePostProgressionBaseModifications", 
    "_removePostProgressionModification", 
    "_removeSkillModifier", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "findFirst", 
    "getParamExtendedData", 
    "isAppropriateVehicle", 
    "isAutoReloadGun", 
    "isAutoShootGun", 
    "isSituationalBonus", 
    "itervalues", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BonusExtractor__extractParamValue", 
    "_BonusExtractor__removeNoEffectCrewBooster", 
    "_BonusExtractor__reorderDevices", 
    "_BonusExtractor__reorderSkills", 
    "_getCopyVehicle", 
    "_removeNonTargetSituationalBonuses", 
    "extractBonus", 
    "getBonusInfo", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__extractParamValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__removeNoEffectCrewBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** Crew and Skills, Visual Effects, User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (devices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.BonusExtractor._removeNonTargetSituationalBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetBonusID, bonusGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor.extractBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusGroup, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusExtractor.getBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.BonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_MODIFICATION", 
    "BATTLE_BOOSTER", 
    "EQUIPMENT", 
    "EXTRA", 
    "OPTIONAL_DEVICE", 
    "PAIR_MODIFICATION", 
    "PERK", 
    "POSSIBLE", 
    "ROLE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.EXTRAS_CAMOUFLAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

camouflageExtras

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface

### gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCopyVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.bonus_helper.BonusExtractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.bonus_helper.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_parameters.bonus_helper.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCopyVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.bonus_helper.BonusExtractor"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.items_parameters.bonus_helper.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.SeasonType"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCopyVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.bonus_helper.BonusExtractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.bonus_helper.VehicleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 139, 
  "attribute_names": [
    "_VehicleParams__adjustmentCoefficient", 
    "_VehicleParams__calcClipFireRate", 
    "_VehicleParams__calcClipFireRateSituational", 
    "_VehicleParams__calcParamWithSkillFactorAmp", 
    "_VehicleParams__calcRealChassisRepairTime", 
    "_VehicleParams__calcReloadTime", 
    "_VehicleParams__calculateCircularVisionRadius", 
    "_VehicleParams__calculateDamageOrPiercingRandom", 
    "_VehicleParams__currentShot", 
    "_VehicleParams__getChassisPhysics", 
    "_VehicleParams__getEnginePhysics", 
    "_VehicleParams__getEnginePower", 
    "_VehicleParams__getFactorValueFromSkill", 
    "_VehicleParams__getGunYawLimits", 
    "_VehicleParams__getInvisibilityValues", 
    "_VehicleParams__getKpiValueFromSkillConfig", 
    "_VehicleParams__getPitchLimitsValues", 
    "_VehicleParams__getRealSpeedLimit", 
    "_VehicleParams__getSwitchOffTime", 
    "_VehicleParams__getSwitchOnTime", 
    "_VehicleParams__getTerrainResistanceFactors", 
    "_VehicleParams__hasAutoReload", 
    "_VehicleParams__hasBurst", 
    "_VehicleParams__hasClipGun", 
    "_VehicleParams__hasDualGun", 
    "_VehicleParams__hasHydraulicSiegeMode", 
    "_VehicleParams__hasTurboshaftSwitchMode", 
    "_VehicleParams__hasTurret", 
    "_VehicleParams__hasTwinGun", 
    "_VehicleParams__hasUnlimitedClipGun", 
    "_VehicleParams__hasUnsupportedSwitchMode", 
    "_VehicleParams__hasVehicleMechanic", 
    "_VehicleParams__hasWheeledSwitchMode", 
    "_VehicleParams__mapGrounds", 
    "_VehicleParams__shotDispersionAngle", 
    "_VehicleParams__speedLimits", 
    "_getVehicleDescriptor", 
    "aimingTime", 
    "aimingTimeSituational", 
    "artNotificationDelayFactor", 
    "artNotificationDelayFactorSituational", 
    "autoReloadTime", 
    "autoReloadTimeSituational", 
    "autoShootClipFireRate", 
    "autoShootClipFireRateSituational", 
    "avgDamage", 
    "avgDamagePerMinute", 
    "avgDamagePerMinuteSituational", 
    "avgDamagePerSecond", 
    "avgPiercingPower", 
    "burstFireRate", 
    "chargeTime", 
    "chassisRepairTime", 
    "chassisRepairTimeSituational", 
    "chassisRotationSpeed", 
    "circularVisionRadius", 
    "circularVisionRadiusSituational", 
    "clipFireRate", 
    "clipFireRateSituational", 
    "continuousShotsPerMinute", 
    "damage", 
    "damagedModulesDetectionTime", 
    "damagedModulesDetectionTimeSituational", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "enginePower", 
    "enginePowerPerTon", 
    "explosionRadius", 
    "fireExtinguishingRate", 
    "getAllDataDict", 
    "getBonuses", 
    "getParamsDict", 
    "getPenalties", 
    "gunYawLimits", 
    "hullArmor", 
    "invisibilityFactorAtShot", 
    "invisibilityMovingFactor", 
    "invisibilityStillFactor", 
    "maxHealth", 
    "maxMutableDamage", 
    "maxPiercingPower", 
    "maxSteeringLockAngle", 
    "mechanicsReloadDelay", 
    "minMutableDamage", 
    "minPiercingPower", 
    "piercingPower", 
    "pitchLimits", 
    "radioDistance", 
    "relativeArmor", 
    "relativeCamouflage", 
    "relativeMobility", 
    "relativePower", 
    "relativeVisibility", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSecsSituational", 
    "reloadTimeSituational", 
    "rocketAccelerationEnginePower", 
    "rocketAccelerationReuseAndDuration", 
    "rocketAccelerationSpeedLimits", 
    "shellLoadingTime", 
    "shellLoadingTimeSituational", 
    "shotDispersionAngle", 
    "shotDispersionAngleSituational", 
    "softGroundFactor", 
    "speedLimits", 
    "stunMaxDuration", 
    "stunMinDuration", 
    "switchOffTime", 
    "switchOnTime", 
    "switchTime", 
    "temperatureAvgDamagePerMinute", 
    "temperatureReloadTime", 
    "turboshaftBurstFireRate", 
    "turboshaftEnginePower", 
    "turboshaftInvisibilityMovingFactor", 
    "turboshaftInvisibilityStillFactor", 
    "turboshaftSpeedModeSpeed", 
    "turboshaftSwitchOffTime", 
    "turboshaftSwitchOnTime", 
    "turboshaftSwitchTime", 
    "turretArmor", 
    "turretRotationSpeed", 
    "turretYawLimits", 
    "twinGunSwitchFireModeTime", 
    "twinGunTopSpeed", 
    "vehicleEnemySpottingTime", 
    "vehicleGunShotDispersionTurretRotation", 
    "vehicleWeight", 
    "wheelRiseSpeed", 
    "wheeledSpeedModeSpeed", 
    "wheeledSwitchOffTime", 
    "wheeledSwitchOnTime", 
    "wheeledSwitchTime", 
    "wheelsRotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__adjustmentCoefficient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRateSituational

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcRealChassisRepairTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateCircularVisionRadius

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__currentShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getChassisPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, power)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getFactorValueFromSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName, argName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getGunYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getInvisibilityValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemDescription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getKpiValueFromSkillConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getPitchLimitsValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getRealSpeedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOffTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getTerrainResistanceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Maps and Environment, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasAutoReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasClipGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasDualGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasHydraulicSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurboshaftSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTwinGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnlimitedClipGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnsupportedSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasVehicleMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasWheeledSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__mapGrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__shotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__speedLimits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams._getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactorSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRateSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinuteSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.burstFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.chargeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadiusSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRateSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.continuousShotsPerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyAfterShotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyCoolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.enginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.enginePowerPerTon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.explosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Visual Effects, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.fireExtinguishingRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.getAllDataDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.gunYawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.hullArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityFactorAtShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityMovingFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityStillFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxSteeringLockAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.mechanicsReloadDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.minMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.minPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.piercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.pitchLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.radioDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeCamouflage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeMobility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeVisibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecsSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationReuseAndDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationSpeedLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngleSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.softGroundFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.speedLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.stunMaxDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.stunMinDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.switchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.switchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.switchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureAvgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftBurstFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityMovingFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityStillFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSpeedModeSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turretArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Armor and Protection, User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.turretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.turretYawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunSwitchFireModeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunTopSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleEnemySpottingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleGunShotDispersionTurretRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleWeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheelRiseSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSpeedModeSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheelsRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.bonus_helper._BonusSorter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusSorter__conditionsSorter", 
    "_BonusSorter__getNumDependencies", 
    "_BonusSorter__notStackSorter", 
    "sort"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__conditionsSorter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__getNumDependencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__notStackSorter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper._BonusSorter.sort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleDescriptor"
  ], 
  "bases": [
    "gui.shared.items_parameters.params.VehicleParams"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams._getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.bonus_helper._loaderMagMasteryValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.bonus_helper._loaderSecondChanceValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.bonus_helper._removeBattleBoosterModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, boosterName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removeCamouflageModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, bonusID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface

### gui.shared.items_parameters.bonus_helper._removeEquipmentModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, eqName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper._removeOptionalDeviceModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, optDevName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removePostProgressionBaseModifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, modificationsName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.items_parameters.bonus_helper._removePostProgressionModification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, modificationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.items_parameters.bonus_helper._removeSkillModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.bonus_helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.getParamExtendedData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.isAppropriateVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.bonus_helper.isAutoReloadGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.isAutoShootGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.isSituationalBonus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.bonus_helper.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor - **INHERITS** -> gui.shared.items_parameters.bonus_helper.BonusExtractor (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **INHERITS** -> gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turretArmor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.minMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasWheeledSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.hullArmor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getRealSpeedLimit (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleEnemySpottingTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.enginePowerPerTon (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__currentShot (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationReuseAndDuration (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasAutoReload (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getInvisibilityValues (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactorSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunTopSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasClipGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.minPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.wheelRiseSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.speedLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams.getBonuses (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.pitchLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcReloadTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunSwitchFireModeTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getTerrainResistanceFactors (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getKpiValueFromSkillConfig (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.relativeArmor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecsSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.mechanicsReloadDelay (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__mapGrounds (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcRealChassisRepairTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getChassisPhysics (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasHydraulicSiegeMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasDualGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasBurst (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.maxMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.switchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasVehicleMechanic (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__speedLimits (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__adjustmentCoefficient (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turretRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.explosionRadius (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnsupportedSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePhysics (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.switchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleGunShotDispersionTurretRotation (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOnTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.wheelsRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleWeight (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePower (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateCircularVisionRadius (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.maxHealth (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.fireExtinguishingRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecs (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turretYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurboshaftSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinuteSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnlimitedClipGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.burstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.relativeMobility (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getGunYawLimits (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.maxPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadius (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.switchTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.gunYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.radioDistance (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationSpeedLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRate (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngleSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftBurstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadiusSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.damage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOffTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurret (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTwinGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRateSituational (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.piercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.relativeVisibility (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.chargeTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__shotDispersionAngle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.softGroundFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.relativePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getFactorValueFromSkill (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getPitchLimitsValues (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.relativeCamouflage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureAvgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.stunMinDuration (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityFactorAtShot (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.VehicleParams.enginePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor - **INHERITS** -> gui.shared.items_parameters.bonus_helper.BonusExtractor (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.bonus_helper.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.KPI.Name (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams - **INHERITS** -> gui.shared.items_parameters.params.VehicleParams (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper._BonusSorter - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper._BonusSorter.sort (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__getNumDependencies (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__conditionsSorter (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__notStackSorter (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor - **INHERITS** -> gui.shared.items_parameters.bonus_helper.BonusExtractor (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.SeasonType - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor._removeNonTargetSituationalBonuses (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderDevices (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor.extractBonus (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__extractParamValue (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor.getBonusInfo (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__removeNoEffectCrewBooster (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor - **DECLARES_METHOD** -> gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderSkills (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.shared.items_parameters.bonus_helper.BonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.bonus_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.bonus_helper - **IMPORTS** -> typing (Runtime module namespace reference)