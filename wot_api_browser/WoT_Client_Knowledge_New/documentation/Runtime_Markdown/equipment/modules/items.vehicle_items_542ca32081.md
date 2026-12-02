# items.vehicle_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.vehicle_items
- **Objects:** 99
- **Updated:** 2026-12-02 11:20:19

## Objects

### items.vehicle_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/vehicle_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BasicItem", 
    "CHASSIS_ITEM_TYPE", 
    "Chassis", 
    "Dict", 
    "Engine", 
    "FORCE_FINITE_SHELL_TAG", 
    "FuelTank", 
    "Gun", 
    "Hull", 
    "INFINITE_SHELL_TAG", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "InstallableItem", 
    "List", 
    "Math", 
    "NamedTuple", 
    "Optional", 
    "Radio", 
    "RandomizationType", 
    "ReflectionMetaclass", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "SHELL_TYPES_INDICES", 
    "Sequence", 
    "Shell", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Turret", 
    "Type", 
    "Union", 
    "VEHICLE_ITEM_STATUS", 
    "VehicleItem", 
    "_ShallowCopyWrapper", 
    "_TYPE_ID_TO_CLASS", 
    "absolute_import", 
    "add_shallow_copy", 
    "chassis_components", 
    "component_constants", 
    "createChassis", 
    "createEngine", 
    "createFuelTank", 
    "createGun", 
    "createInstallableItem", 
    "createRadio", 
    "createShell", 
    "createTurret", 
    "functools", 
    "gun_components", 
    "makeIntCompactDescrByID", 
    "nations", 
    "shared_components", 
    "shell_components", 
    "sound_components", 
    "typing", 
    "viewvalues", 
    "with_metaclass"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.ATTACK_REASON"
}

**Additional Topics:** Vehicles

### items.vehicle_items.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.ATTACK_REASON"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.shortUserString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.BasicItem.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.CHASSIS_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MONOLITHIC", 
    "SEPARATE", 
    "TRACK_WITHIN_TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.Chassis

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AODecals", 
    "_chassisType", 
    "bboxManager", 
    "brakeForce", 
    "bulkHealthFactor", 
    "carryingTriangles", 
    "chassisLodDistance", 
    "chassisType", 
    "copy", 
    "customEffects", 
    "customizableVehicleAreas", 
    "drivingWheelsSizes", 
    "effects", 
    "generalWheelsAnimatorConfig", 
    "groundNodes", 
    "hullAimingSound", 
    "hullPosition", 
    "isTrackWithinTrack", 
    "leveredSuspension", 
    "minPlaneNormalY", 
    "navmeshGirth", 
    "objectSlots", 
    "physicalTracks", 
    "prefabs", 
    "rotationIsAroundCenter", 
    "rotationSpeed", 
    "rotationSpeedLimit", 
    "shotDispersionFactors", 
    "slotPrefabs", 
    "specificFriction", 
    "splineDesc", 
    "suspensionSpringsLength", 
    "terrainResistance", 
    "topRightCarryingPoint", 
    "totalBBox", 
    "traces", 
    "trackNodes", 
    "trackPairs", 
    "trackSplineParams", 
    "tracks", 
    "wheelHealthParams", 
    "wheels", 
    "wheelsArmor"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.Chassis.chassisType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Chassis"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.Chassis.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Chassis"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.Chassis.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Chassis"
}

**Additional Topics:** Vehicle Physics and Movement, Vehicles

### items.vehicle_items.Chassis.totalBBox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Chassis"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.Dict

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

**Additional Topics:** Vehicles

### items.vehicle_items.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Dict"
}

**Additional Topics:** Vehicles

### items.vehicle_items.Engine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "copy", 
    "fireStartingChance", 
    "minFireStartingDamage", 
    "power", 
    "rpm_max", 
    "rpm_min"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.Engine.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Engine"
}

**Additional Topics:** Vehicles

### items.vehicle_items.FORCE_FINITE_SHELL_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

forceFinite

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.FuelTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.Gun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "aimingTime", 
    "animateEmblemSlots", 
    "autoShoot", 
    "autoreload", 
    "autoreloadHasBoost", 
    "burst", 
    "clip", 
    "controllableReload", 
    "copy", 
    "customizableVehicleAreas", 
    "drivenJoints", 
    "dualAccuracy", 
    "dualGun", 
    "edgeByVisualModel", 
    "effects", 
    "effectsCaliber", 
    "forcedReloadTime", 
    "hasClip", 
    "impulse", 
    "invisibilityFactorAtShot", 
    "isDamageMutable", 
    "maxAmmo", 
    "mechanicsParams", 
    "multiGun", 
    "multiGunState", 
    "muzzleBrake", 
    "objectSlots", 
    "pitchLimits", 
    "prefabBased", 
    "prefabEffects", 
    "prefabs", 
    "recoil", 
    "reloadEffect", 
    "reloadTime", 
    "rotationSpeed", 
    "secondaryGunID", 
    "shootImpulses", 
    "shotDispersionAngle", 
    "shotDispersionFactors", 
    "shotOffset", 
    "shots", 
    "slotPrefabs", 
    "staticPitch", 
    "staticTurretYaw", 
    "turretYawLimits", 
    "twinGun"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Gun.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Gun"
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Gun.hasClip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Gun"
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Gun.multiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Gun"
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Gun.prefabBased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Gun"
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Hull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AODecals", 
    "ammoBayHealth", 
    "armorHomogenization", 
    "burnoutAnimation", 
    "camouflage", 
    "copy", 
    "customEffects", 
    "customizableVehicleAreas", 
    "emblemSlots", 
    "fakeTurrets", 
    "hangarShadowTexture", 
    "hitTester", 
    "hitTesterManager", 
    "materials", 
    "maxHealth", 
    "models", 
    "modelsSets", 
    "objectSlots", 
    "prefabs", 
    "primaryArmor", 
    "slotPrefabs", 
    "slotsAnchors", 
    "swinging", 
    "turretHardPoints", 
    "turretPitches", 
    "turretPositions", 
    "variantMatch", 
    "variantName", 
    "weight"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.Hull.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Hull"
}

**Additional Topics:** Vehicles

### items.vehicle_items.Hull.hitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Hull"
}

**Additional Topics:** Vehicles

### items.vehicle_items.INFINITE_SHELL_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infinite

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.ITEM_TYPES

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

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "armorHomogenization", 
    "camouflage", 
    "chanceToHit", 
    "copy", 
    "emblemSlots", 
    "healthBurnPerSec", 
    "healthParams", 
    "healthRegenPerSec", 
    "hitTester", 
    "hitTesterManager", 
    "hysteresisHealth", 
    "materials", 
    "maxHealth", 
    "maxRegenHealth", 
    "maxRepairCost", 
    "models", 
    "modelsSets", 
    "repairCost", 
    "repairSpeedLimiter", 
    "repairTime", 
    "slotsAnchors", 
    "sounds", 
    "unlocks", 
    "weight"
  ], 
  "bases": [
    "items.vehicle_items.VehicleItem"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem.chanceToHit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem.healthBurnPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicle_items.InstallableItem.healthRegenPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicle_items.InstallableItem.hitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem.hysteresisHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicle_items.InstallableItem.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicle_items.InstallableItem.maxRegenHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Damage and Destruction, Vehicles

### items.vehicle_items.InstallableItem.maxRepairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.InstallableItem.repairSpeedLimiter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.InstallableItem.repairTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items.List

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

**Additional Topics:** Vehicles

### items.vehicle_items.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.List"
}

**Additional Topics:** Vehicles

### items.vehicle_items.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.Radio

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "distance", 
    "radarCooldown", 
    "radarRadius"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.Radio.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Radio"
}

**Additional Topics:** Vehicles

### items.vehicle_items.RandomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NORMAL", 
    "UNIFORM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.ReflectionMetaclass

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

### items.vehicle_items.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.ReflectionMetaclass"
}

**Additional Topics:** Python API and Object Model, Vehicles

### items.vehicle_items.SHELL_MECHANICS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Sequence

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
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.Sequence._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Sequence"
}

**Additional Topics:** Vehicles

### items.vehicle_items.Shell

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "armorDamage", 
    "caliber", 
    "chanceToHitByProjectileModifier", 
    "checkMechanics", 
    "checkType", 
    "damageRandomization", 
    "damageRandomizationType", 
    "deviceDamage", 
    "dynamicEffectsIndexes", 
    "effectsCaliber", 
    "effectsIndex", 
    "hasStun", 
    "icon", 
    "iconName", 
    "isArmorPercingType", 
    "isDamageMutable", 
    "isForceFinite", 
    "isForceTracer", 
    "isGold", 
    "isInfinite", 
    "isModernHE", 
    "isPiercingDistanceDependent", 
    "isTracer", 
    "kind", 
    "kindIdx", 
    "maxDistance", 
    "obstaclesDamage", 
    "obstaclesPowerReduction", 
    "piercingPowerRandomization", 
    "piercingPowerRandomizationType", 
    "prefabEffectsIndex", 
    "prereqEffectIndexes", 
    "secondaryAttackReason", 
    "stun", 
    "type"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.checkMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *mechanics)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.checkType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *types)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.hasStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.isArmorPercingType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.isForceFinite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.isInfinite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.isModernHE

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Vehicles

### items.vehicle_items.Shell.isPiercingDistanceDependent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Penetration and Ricochets, Vehicles

### items.vehicle_items.Shell.kind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.kindIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.Shell.prereqEffectIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Vehicles

### items.vehicle_items.SoftException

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### items.vehicle_items.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.vehicle_items.Tuple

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

**Additional Topics:** Vehicles

### items.vehicle_items.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Tuple"
}

**Additional Topics:** Vehicles

### items.vehicle_items.Turret

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AODecals", 
    "ceilless", 
    "circularVisionRadius", 
    "copy", 
    "customizableVehicleAreas", 
    "gunJointPitch", 
    "gunPosition", 
    "guns", 
    "invisibilityFactor", 
    "isGunCarriage", 
    "multiGun", 
    "objectSlots", 
    "physicsShape", 
    "prefabs", 
    "primaryArmor", 
    "rotationSpeed", 
    "secondaryGuns", 
    "showEmblemsOnGun", 
    "slotPrefabs", 
    "surveyingDeviceHealth", 
    "turretDetachmentEffects", 
    "turretRotatorHealth", 
    "turretRotatorSoundGear", 
    "turretRotatorSoundManual"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Turret.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Turret"
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Turret.isGunCarriage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Turret"
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.Type"
}

**Additional Topics:** Vehicles

### items.vehicle_items.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.VEHICLE_ITEM_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EMPTY", 
    "LOCAL", 
    "SHARED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.VehicleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "level", 
    "status"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.VehicleItem.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (source, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_items.VehicleItem"
}

**Additional Topics:** Vehicles

### items.vehicle_items._ShallowCopyWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShallowCopyWrapper__exclude"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_items.add_shallow_copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*exclude)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.createChassis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.vehicle_items.createEngine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.createFuelTank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.createGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.createInstallableItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, nationID, itemID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.createRadio

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.createShell

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Vehicles

### items.vehicle_items.createTurret

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, componentID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### items.vehicle_items.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_items.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### items.vehicle_items.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Vehicles

## Relationships

- items.vehicle_items.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items.FuelTank - **INHERITS** -> items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Turret - **INHERITS** -> items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Turret - **DECLARES_METHOD** -> items.vehicle_items.Turret.copy (Runtime class dictionary)
- items.vehicle_items.Turret - **DECLARES_PROPERTY** -> items.vehicle_items.Turret.isGunCarriage (Runtime property descriptor)
- items.vehicle_items - **IMPORTS** -> functools (Runtime module namespace reference)
- items.vehicle_items.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.vehicle_items.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.vehicle_items.Dict - **DECLARES_METHOD** -> items.vehicle_items.Dict._gorg (Runtime class dictionary)
- items.vehicle_items.InstallableItem - **INHERITS** -> items.vehicle_items.VehicleItem (Runtime class __bases__)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.repairSpeedLimiter (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.maxRepairCost (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_METHOD** -> items.vehicle_items.InstallableItem.copy (Runtime class dictionary)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.maxRegenHealth (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.chanceToHit (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.repairTime (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.repairCost (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.hysteresisHealth (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.maxHealth (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.healthBurnPerSec (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.hitTester (Runtime property descriptor)
- items.vehicle_items.InstallableItem - **DECLARES_PROPERTY** -> items.vehicle_items.InstallableItem.healthRegenPerSec (Runtime property descriptor)
- items.vehicle_items._ShallowCopyWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- items.vehicle_items.Type - **DECLARES_METHOD** -> items.vehicle_items.Type._gorg (Runtime class dictionary)
- items.vehicle_items.BasicItem - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.vehicle_items.BasicItem - **DECLARES_PROPERTY** -> items.vehicle_items.BasicItem.itemTypeName (Runtime property descriptor)
- items.vehicle_items.BasicItem - **DECLARES_PROPERTY** -> items.vehicle_items.BasicItem.description (Runtime property descriptor)
- items.vehicle_items.BasicItem - **DECLARES_PROPERTY** -> items.vehicle_items.BasicItem.shortUserString (Runtime property descriptor)
- items.vehicle_items.BasicItem - **DECLARES_METHOD** -> items.vehicle_items.BasicItem._getDescription (Runtime class dictionary)
- items.vehicle_items.BasicItem - **DECLARES_PROPERTY** -> items.vehicle_items.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.vehicle_items.BasicItem - **DECLARES_PROPERTY** -> items.vehicle_items.BasicItem.userString (Runtime property descriptor)
- items.vehicle_items.BasicItem - **DECLARES_PROPERTY** -> items.vehicle_items.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.vehicle_items.BasicItem - **DECLARES_METHOD** -> items.vehicle_items.BasicItem.copy (Runtime class dictionary)
- items.vehicle_items.Engine - **INHERITS** -> items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Engine - **DECLARES_METHOD** -> items.vehicle_items.Engine.copy (Runtime class dictionary)
- items.vehicle_items.Shell - **INHERITS** -> items.basic_item.BasicItem (Runtime class __bases__)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.kindIdx (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.hasStun (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_METHOD** -> items.vehicle_items.Shell.checkType (Runtime class dictionary)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.isInfinite (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.isModernHE (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.kind (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.isPiercingDistanceDependent (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.isArmorPercingType (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.isForceFinite (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_PROPERTY** -> items.vehicle_items.Shell.prereqEffectIndexes (Runtime property descriptor)
- items.vehicle_items.Shell - **DECLARES_METHOD** -> items.vehicle_items.Shell.checkMechanics (Runtime class dictionary)
- items.vehicle_items.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.vehicle_items.Tuple - **DECLARES_METHOD** -> items.vehicle_items.Tuple._gorg (Runtime class dictionary)
- items.vehicle_items - **IMPORTS** -> items.components.sound_components (Runtime module namespace reference)
- items.vehicle_items - **IMPORTS** -> items.components.shell_components (Runtime module namespace reference)
- items.vehicle_items.Chassis - **INHERITS** -> items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Chassis - **DECLARES_METHOD** -> items.vehicle_items.Chassis.copy (Runtime class dictionary)
- items.vehicle_items.Chassis - **DECLARES_PROPERTY** -> items.vehicle_items.Chassis.totalBBox (Runtime property descriptor)
- items.vehicle_items.Chassis - **DECLARES_PROPERTY** -> items.vehicle_items.Chassis.isTrackWithinTrack (Runtime property descriptor)
- items.vehicle_items.Chassis - **DECLARES_PROPERTY** -> items.vehicle_items.Chassis.chassisType (Runtime property descriptor)
- items.vehicle_items - **IMPORTS** -> Math (Runtime module namespace reference)
- items.vehicle_items - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.vehicle_items.Radio - **INHERITS** -> items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Radio - **DECLARES_METHOD** -> items.vehicle_items.Radio.copy (Runtime class dictionary)
- items.vehicle_items.CHASSIS_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items - **IMPORTS** -> typing (Runtime module namespace reference)
- items.vehicle_items.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.vehicle_items.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.vehicle_items.List - **DECLARES_METHOD** -> items.vehicle_items.List._gorg (Runtime class dictionary)
- items.vehicle_items.Gun - **INHERITS** -> items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Gun - **DECLARES_PROPERTY** -> items.vehicle_items.Gun.hasClip (Runtime property descriptor)
- items.vehicle_items.Gun - **DECLARES_PROPERTY** -> items.vehicle_items.Gun.multiGun (Runtime property descriptor)
- items.vehicle_items.Gun - **DECLARES_PROPERTY** -> items.vehicle_items.Gun.prefabBased (Runtime property descriptor)
- items.vehicle_items.Gun - **DECLARES_METHOD** -> items.vehicle_items.Gun.copy (Runtime class dictionary)
- items.vehicle_items - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.vehicle_items.VehicleItem - **INHERITS** -> items.basic_item.BasicItem (Runtime class __bases__)
- items.vehicle_items.VehicleItem - **DECLARES_METHOD** -> items.vehicle_items.VehicleItem.copy (Runtime class dictionary)
- items.vehicle_items.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items.ReflectionMetaclass - **DECLARES_METHOD** -> items.vehicle_items.ReflectionMetaclass.mro (Runtime class dictionary)
- items.vehicle_items.Hull - **INHERITS** -> items.basic_item.BasicItem (Runtime class __bases__)
- items.vehicle_items.Hull - **DECLARES_METHOD** -> items.vehicle_items.Hull.copy (Runtime class dictionary)
- items.vehicle_items.Hull - **DECLARES_PROPERTY** -> items.vehicle_items.Hull.hitTester (Runtime property descriptor)
- items.vehicle_items.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.vehicle_items.VEHICLE_ITEM_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items.Sequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- items.vehicle_items.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- items.vehicle_items.Sequence - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- items.vehicle_items.Sequence - **INHERITS** -> typing.Container (Runtime class __bases__)
- items.vehicle_items.Sequence - **DECLARES_METHOD** -> items.vehicle_items.Sequence._gorg (Runtime class dictionary)
- items.vehicle_items.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items.ATTACK_REASON - **DECLARES_METHOD** -> items.vehicle_items.ATTACK_REASON.getIndex (Runtime class dictionary)
- items.vehicle_items.ATTACK_REASON - **DECLARES_METHOD** -> items.vehicle_items.ATTACK_REASON.getValue (Runtime class dictionary)
- items.vehicle_items - **IMPORTS** -> nations (Runtime module namespace reference)
- items.vehicle_items - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.vehicle_items.RandomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_items - **IMPORTS** -> items.components.gun_components (Runtime module namespace reference)
- items.vehicle_items - **IMPORTS** -> items.components.chassis_components (Runtime module namespace reference)