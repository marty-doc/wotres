# items.components.component_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.component_constants
- **Objects:** 145
- **Updated:** 2026-12-02 11:20:07

## Objects

### items.components.component_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/component_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ALLOWED_ATTACHMENT_SLOTS", 
    "ALLOWED_EMBLEM_SLOTS", 
    "ALLOWED_MISC_SLOTS", 
    "ALLOWED_PROJECTION_DECALS_ANCHORS", 
    "ALLOWED_SLOTS_ANCHORS", 
    "AutoShoot", 
    "Autoreload", 
    "ControllableReload", 
    "DEFAULT_ARMOR_HOMOGENIZATION", 
    "DEFAULT_DAMAGE_RANDOMIZATION", 
    "DEFAULT_ENABLE_TRACE_RICOCHET", 
    "DEFAULT_FAKE_TURRETS", 
    "DEFAULT_GUN_AUTORELOAD", 
    "DEFAULT_GUN_AUTOSHOOT", 
    "DEFAULT_GUN_BURST", 
    "DEFAULT_GUN_CLIP", 
    "DEFAULT_GUN_DUALGUN", 
    "DEFAULT_GUN_DUAL_ACCURACY", 
    "DEFAULT_GUN_TWINGUN", 
    "DEFAULT_HULL_VARIANT_MATCH", 
    "DEFAULT_INVISIBILITY_FACTOR", 
    "DEFAULT_MODERN_HE_OBSTACLE_PENETRATION", 
    "DEFAULT_MODERN_HE_SHIELD_PENETRATION", 
    "DEFAULT_PIERCING_POWER_RANDOMIZATION", 
    "DEFAULT_PIERCING_SPALLS", 
    "DEFAULT_PREMIUM_VEHICLE_XP_FACTOR", 
    "DEFAULT_SPECIFIC_FRICTION", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "DYNAMIC_SHOT_MAX_COUNT", 
    "DualAccuracy", 
    "DualGun", 
    "DynamicShotEffect", 
    "EMPTY_DICT", 
    "EMPTY_LIST", 
    "EMPTY_STRING", 
    "EMPTY_TAGS", 
    "EMPTY_TUPLE", 
    "HP_TO_WATTS", 
    "INFLUENCE_ALL", 
    "INFLUENCE_ALLY", 
    "INFLUENCE_ENEMY", 
    "INVALID_EFFECT_INDEX", 
    "KG_TO_NEWTON", 
    "KMH_TO_MS", 
    "LEVEL", 
    "MAIN_TRACK_PAIR_IDX", 
    "MODERN_HE_DAMAGE_ABSORPTION_FACTOR", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_DESTRUCTIBLES", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS", 
    "MS_TO_KMH", 
    "MultiGunState", 
    "MuzzleBrakeType", 
    "ONE_FLOAT", 
    "ONE_INT", 
    "ObjectSlotType", 
    "ShootImpulse", 
    "SoftException", 
    "TANKMEN_GROUPS", 
    "TrackState", 
    "TwinGun", 
    "UNDEFINED_ITEM_TYPE_ID", 
    "Vector3", 
    "ZERO_FLOAT", 
    "ZERO_INT", 
    "ZERO_TUPLE2", 
    "ZERO_VECTOR3", 
    "_ReadOnlyDict", 
    "absolute_import", 
    "collections", 
    "enum", 
    "reflectedNamedTuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.AutoShoot

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AutoShoot(maxShotDispersion, groupSize, shotDispersionPerShot, aimingDelay)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aimingDelay", 
    "groupSize", 
    "maxShotDispersion", 
    "shotDispersionPerShot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.AutoShoot._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.AutoShoot._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AutoShoot object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.AutoShoot._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AutoShoot object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.AutoShoot.aimingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.AutoShoot.groupSize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.AutoShoot.maxShotDispersion

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.AutoShoot.shotDispersionPerShot

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Autoreload(reloadTime, boostStartTime, boostResidueTime, boostFraction)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "boostFraction", 
    "boostResidueTime", 
    "boostStartTime", 
    "reloadTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Autoreload object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Autoreload object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload.boostFraction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload.boostResidueTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload.boostStartTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Autoreload.reloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ControllableReload

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ControllableReload(allowToReloadAfterShot,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "allowToReloadAfterShot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ControllableReload._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.ControllableReload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ControllableReload._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ControllableReload object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.ControllableReload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ControllableReload._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ControllableReload object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.ControllableReload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ControllableReload.allowToReloadAfterShot

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ControllableReload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_ARMOR_HOMOGENIZATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_DAMAGE_RANDOMIZATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_ENABLE_TRACE_RICOCHET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.DEFAULT_GUN_AUTORELOAD

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "reloadTime", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "boostStartTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "boostResidueTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "boostFraction", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.Autoreload"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_GUN_AUTOSHOOT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "maxShotDispersion", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "groupSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "shotDispersionPerShot", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "aimingDelay", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_GUN_DUALGUN

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "chargeTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "shootImpulse", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "reloadLockTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "reloadTimes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "rateTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "chargeThreshold", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "afterShotDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "preChargeIndication", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "chargeCancelTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_GUN_DUAL_ACCURACY

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "afterShotDispersionAngle", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "coolingDelay", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.DualAccuracy"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_GUN_TWINGUN

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "afterShotDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "gunMarkerOffset", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "shootImpulse", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "twinGunReloadTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_INVISIBILITY_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### items.components.component_constants.DEFAULT_MODERN_HE_OBSTACLE_PENETRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.DEFAULT_MODERN_HE_SHIELD_PENETRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.DEFAULT_PIERCING_POWER_RANDOMIZATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.DEFAULT_PIERCING_SPALLS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.DEFAULT_PREMIUM_VEHICLE_XP_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### items.components.component_constants.DEFAULT_SPECIFIC_FRICTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6867

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.DYNAMIC_SHOT_MAX_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualAccuracy

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DualAccuracy(afterShotDispersionAngle, coolingDelay)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "afterShotDispersionAngle", 
    "coolingDelay"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.DualAccuracy._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DualAccuracy"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.DualAccuracy._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DualAccuracy object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DualAccuracy"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.DualAccuracy._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DualAccuracy object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DualAccuracy"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.DualAccuracy.afterShotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualAccuracy"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.DualAccuracy.coolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualAccuracy"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.DualGun

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DualGun(chargeTime, shootImpulse, reloadLockTime, reloadTimes, rateTime, chargeThreshold, afterShotDelay, preChargeIndication, chargeCancelTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "afterShotDelay", 
    "chargeCancelTime", 
    "chargeThreshold", 
    "chargeTime", 
    "preChargeIndication", 
    "rateTime", 
    "reloadLockTime", 
    "reloadTimes", 
    "shootImpulse"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.DualGun._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DualGun object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DualGun object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.afterShotDelay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.DualGun.chargeCancelTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.chargeThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.chargeTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.preChargeIndication

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.rateTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.reloadLockTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.reloadTimes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DualGun.shootImpulse

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DynamicShotEffect(effectsIndex, minShotsCount, maxShotsCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectsIndex", 
    "maxShotsCount", 
    "minShotsCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DynamicShotEffect object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DynamicShotEffect object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect.effectsIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect.maxShotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.DynamicShotEffect.minShotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.EMPTY_DICT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "items.components.component_constants._ReadOnlyDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.HP_TO_WATTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

735.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.INFLUENCE_ALL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.INFLUENCE_ALLY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.INFLUENCE_ENEMY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.INVALID_EFFECT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.component_constants.KG_TO_NEWTON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9.81

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.KMH_TO_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.27778

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MAIN_TRACK_PAIR_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.MODERN_HE_DAMAGE_ABSORPTION_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### items.components.component_constants.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_DESTRUCTIBLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.component_constants.MS_TO_KMH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.5999712

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MultiGunState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MultiGunState(gunIndexes, multiGun)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gunIndexes", 
    "multiGun"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MultiGunState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.MultiGunState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MultiGunState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MultiGunState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.MultiGunState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MultiGunState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MultiGunState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.MultiGunState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MultiGunState.gunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.MultiGunState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MultiGunState.multiGun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.MultiGunState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MuzzleBrakeType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ANGLED", 
    "HORIZONTAL", 
    "NONE", 
    "RADIAL", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.MuzzleBrakeType._member_type_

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
  "owner_class": "items.components.component_constants.MuzzleBrakeType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### items.components.component_constants.ONE_FLOAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ONE_INT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ObjectSlotType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShootImpulse(magnitude, applicationPoint, isStillSafe)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applicationPoint", 
    "isStillSafe", 
    "magnitude"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.ShootImpulse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShootImpulse object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.ShootImpulse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShootImpulse object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.ShootImpulse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse.applicationPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ShootImpulse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse.isStillSafe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ShootImpulse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ShootImpulse.magnitude

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ShootImpulse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.SoftException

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

### items.components.component_constants.TrackState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackState(isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hitPoint", 
    "isBroken", 
    "isDebris"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TrackState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TrackState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TrackState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TrackState.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TrackState.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TrackState.isDebris

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.component_constants.TwinGun

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TwinGun(afterShotDelay, gunMarkerOffset, shootImpulse, twinGunReloadTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "afterShotDelay", 
    "gunMarkerOffset", 
    "shootImpulse", 
    "twinGunReloadTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Equipment and Consumables, User Interface

### items.components.component_constants.TwinGun._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.TwinGun._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TwinGun object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.TwinGun._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TwinGun object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.TwinGun.afterShotDelay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.component_constants.TwinGun.gunMarkerOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Battle Interface and HUD

### items.components.component_constants.TwinGun.shootImpulse

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.TwinGun.twinGunReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns

### items.components.component_constants.UNDEFINED_ITEM_TYPE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### items.components.component_constants.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### items.components.component_constants.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### items.components.component_constants.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### items.components.component_constants.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.component_constants.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ZERO_FLOAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.ZERO_INT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants._ReadOnlyDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants._ReadOnlyDict.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.component_constants._ReadOnlyDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.component_constants.reflectedNamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- items.components.component_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants._ReadOnlyDict (Instance found in module global namespace)
- items.components.component_constants.MultiGunState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.MultiGunState - **DECLARES_METHOD** -> items.components.component_constants.MultiGunState._make (Runtime class dictionary)
- items.components.component_constants.MultiGunState - **DECLARES_PROPERTY** -> items.components.component_constants.MultiGunState.multiGun (Runtime property descriptor)
- items.components.component_constants.MultiGunState - **DECLARES_METHOD** -> items.components.component_constants.MultiGunState._replace (Runtime class dictionary)
- items.components.component_constants.MultiGunState - **DECLARES_METHOD** -> items.components.component_constants.MultiGunState._asdict (Runtime class dictionary)
- items.components.component_constants.MultiGunState - **DECLARES_PROPERTY** -> items.components.component_constants.MultiGunState.gunIndexes (Runtime property descriptor)
- items.components.component_constants.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.set (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.flatDistTo (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.distTo (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.pitch (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.distSqrTo (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.cross2D (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.scale (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.angle (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.setVector (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.yaw (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.getVector (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.isZero (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.lengthSquared (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.tuple (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.normalise (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.setPitchYaw (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.isReference (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.z (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.list (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.signedAngle (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.length (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.y (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_PROPERTY** -> items.components.component_constants.Vector3.x (Runtime property descriptor)
- items.components.component_constants.Vector3 - **DECLARES_METHOD** -> items.components.component_constants.Vector3.dot (Runtime class dictionary)
- items.components.component_constants.DualAccuracy - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.DualAccuracy - **DECLARES_PROPERTY** -> items.components.component_constants.DualAccuracy.coolingDelay (Runtime property descriptor)
- items.components.component_constants.DualAccuracy - **DECLARES_METHOD** -> items.components.component_constants.DualAccuracy._make (Runtime class dictionary)
- items.components.component_constants.DualAccuracy - **DECLARES_METHOD** -> items.components.component_constants.DualAccuracy._replace (Runtime class dictionary)
- items.components.component_constants.DualAccuracy - **DECLARES_METHOD** -> items.components.component_constants.DualAccuracy._asdict (Runtime class dictionary)
- items.components.component_constants.DualAccuracy - **DECLARES_PROPERTY** -> items.components.component_constants.DualAccuracy.afterShotDispersionAngle (Runtime property descriptor)
- items.components.component_constants.ShootImpulse - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.ShootImpulse - **DECLARES_PROPERTY** -> items.components.component_constants.ShootImpulse.applicationPoint (Runtime property descriptor)
- items.components.component_constants.ShootImpulse - **DECLARES_METHOD** -> items.components.component_constants.ShootImpulse._make (Runtime class dictionary)
- items.components.component_constants.ShootImpulse - **DECLARES_PROPERTY** -> items.components.component_constants.ShootImpulse.isStillSafe (Runtime property descriptor)
- items.components.component_constants.ShootImpulse - **DECLARES_METHOD** -> items.components.component_constants.ShootImpulse._replace (Runtime class dictionary)
- items.components.component_constants.ShootImpulse - **DECLARES_PROPERTY** -> items.components.component_constants.ShootImpulse.magnitude (Runtime property descriptor)
- items.components.component_constants.ShootImpulse - **DECLARES_METHOD** -> items.components.component_constants.ShootImpulse._asdict (Runtime class dictionary)
- items.components.component_constants.ObjectSlotType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.component_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants.DualAccuracy (Instance found in module global namespace)
- items.components.component_constants.MuzzleBrakeType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- items.components.component_constants.MuzzleBrakeType - **DECLARES_METHOD** -> items.components.component_constants.MuzzleBrakeType._member_type_ (Runtime class dictionary)
- items.components.component_constants.TrackState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.TrackState - **DECLARES_PROPERTY** -> items.components.component_constants.TrackState.isBroken (Runtime property descriptor)
- items.components.component_constants.TrackState - **DECLARES_METHOD** -> items.components.component_constants.TrackState._make (Runtime class dictionary)
- items.components.component_constants.TrackState - **DECLARES_METHOD** -> items.components.component_constants.TrackState._replace (Runtime class dictionary)
- items.components.component_constants.TrackState - **DECLARES_PROPERTY** -> items.components.component_constants.TrackState.hitPoint (Runtime property descriptor)
- items.components.component_constants.TrackState - **DECLARES_METHOD** -> items.components.component_constants.TrackState._asdict (Runtime class dictionary)
- items.components.component_constants.TrackState - **DECLARES_PROPERTY** -> items.components.component_constants.TrackState.isDebris (Runtime property descriptor)
- items.components.component_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants.Autoreload (Instance found in module global namespace)
- items.components.component_constants - **IMPORTS** -> collections (Runtime module namespace reference)
- items.components.component_constants.AutoShoot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.AutoShoot - **DECLARES_METHOD** -> items.components.component_constants.AutoShoot._make (Runtime class dictionary)
- items.components.component_constants.AutoShoot - **DECLARES_METHOD** -> items.components.component_constants.AutoShoot._replace (Runtime class dictionary)
- items.components.component_constants.AutoShoot - **DECLARES_METHOD** -> items.components.component_constants.AutoShoot._asdict (Runtime class dictionary)
- items.components.component_constants.AutoShoot - **DECLARES_PROPERTY** -> items.components.component_constants.AutoShoot.groupSize (Runtime property descriptor)
- items.components.component_constants.AutoShoot - **DECLARES_PROPERTY** -> items.components.component_constants.AutoShoot.maxShotDispersion (Runtime property descriptor)
- items.components.component_constants.AutoShoot - **DECLARES_PROPERTY** -> items.components.component_constants.AutoShoot.aimingDelay (Runtime property descriptor)
- items.components.component_constants.AutoShoot - **DECLARES_PROPERTY** -> items.components.component_constants.AutoShoot.shotDispersionPerShot (Runtime property descriptor)
- items.components.component_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- items.components.component_constants.DynamicShotEffect - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.DynamicShotEffect - **DECLARES_METHOD** -> items.components.component_constants.DynamicShotEffect._make (Runtime class dictionary)
- items.components.component_constants.DynamicShotEffect - **DECLARES_PROPERTY** -> items.components.component_constants.DynamicShotEffect.minShotsCount (Runtime property descriptor)
- items.components.component_constants.DynamicShotEffect - **DECLARES_PROPERTY** -> items.components.component_constants.DynamicShotEffect.effectsIndex (Runtime property descriptor)
- items.components.component_constants.DynamicShotEffect - **DECLARES_PROPERTY** -> items.components.component_constants.DynamicShotEffect.maxShotsCount (Runtime property descriptor)
- items.components.component_constants.DynamicShotEffect - **DECLARES_METHOD** -> items.components.component_constants.DynamicShotEffect._replace (Runtime class dictionary)
- items.components.component_constants.DynamicShotEffect - **DECLARES_METHOD** -> items.components.component_constants.DynamicShotEffect._asdict (Runtime class dictionary)
- items.components.component_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants.DualGun (Instance found in module global namespace)
- items.components.component_constants.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.components.component_constants.Autoreload - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.Autoreload - **DECLARES_METHOD** -> items.components.component_constants.Autoreload._make (Runtime class dictionary)
- items.components.component_constants.Autoreload - **DECLARES_METHOD** -> items.components.component_constants.Autoreload._replace (Runtime class dictionary)
- items.components.component_constants.Autoreload - **DECLARES_METHOD** -> items.components.component_constants.Autoreload._asdict (Runtime class dictionary)
- items.components.component_constants.Autoreload - **DECLARES_PROPERTY** -> items.components.component_constants.Autoreload.boostResidueTime (Runtime property descriptor)
- items.components.component_constants.Autoreload - **DECLARES_PROPERTY** -> items.components.component_constants.Autoreload.boostFraction (Runtime property descriptor)
- items.components.component_constants.Autoreload - **DECLARES_PROPERTY** -> items.components.component_constants.Autoreload.reloadTime (Runtime property descriptor)
- items.components.component_constants.Autoreload - **DECLARES_PROPERTY** -> items.components.component_constants.Autoreload.boostStartTime (Runtime property descriptor)
- items.components.component_constants.TwinGun - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.TwinGun - **DECLARES_METHOD** -> items.components.component_constants.TwinGun._make (Runtime class dictionary)
- items.components.component_constants.TwinGun - **DECLARES_PROPERTY** -> items.components.component_constants.TwinGun.afterShotDelay (Runtime property descriptor)
- items.components.component_constants.TwinGun - **DECLARES_METHOD** -> items.components.component_constants.TwinGun._replace (Runtime class dictionary)
- items.components.component_constants.TwinGun - **DECLARES_METHOD** -> items.components.component_constants.TwinGun._asdict (Runtime class dictionary)
- items.components.component_constants.TwinGun - **DECLARES_PROPERTY** -> items.components.component_constants.TwinGun.twinGunReloadTime (Runtime property descriptor)
- items.components.component_constants.TwinGun - **DECLARES_PROPERTY** -> items.components.component_constants.TwinGun.gunMarkerOffset (Runtime property descriptor)
- items.components.component_constants.TwinGun - **DECLARES_PROPERTY** -> items.components.component_constants.TwinGun.shootImpulse (Runtime property descriptor)
- items.components.component_constants._ReadOnlyDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.components.component_constants._ReadOnlyDict - **DECLARES_METHOD** -> items.components.component_constants._ReadOnlyDict.update (Runtime class dictionary)
- items.components.component_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants.TwinGun (Instance found in module global namespace)
- items.components.component_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants.AutoShoot (Instance found in module global namespace)
- items.components.component_constants.ControllableReload - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.ControllableReload - **DECLARES_METHOD** -> items.components.component_constants.ControllableReload._make (Runtime class dictionary)
- items.components.component_constants.ControllableReload - **DECLARES_PROPERTY** -> items.components.component_constants.ControllableReload.allowToReloadAfterShot (Runtime property descriptor)
- items.components.component_constants.ControllableReload - **DECLARES_METHOD** -> items.components.component_constants.ControllableReload._replace (Runtime class dictionary)
- items.components.component_constants.ControllableReload - **DECLARES_METHOD** -> items.components.component_constants.ControllableReload._asdict (Runtime class dictionary)
- items.components.component_constants.DualGun - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.DualGun - **DECLARES_METHOD** -> items.components.component_constants.DualGun._make (Runtime class dictionary)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.afterShotDelay (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.reloadLockTime (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_METHOD** -> items.components.component_constants.DualGun._replace (Runtime class dictionary)
- items.components.component_constants.DualGun - **DECLARES_METHOD** -> items.components.component_constants.DualGun._asdict (Runtime class dictionary)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.chargeTime (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.chargeCancelTime (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.rateTime (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.preChargeIndication (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.chargeThreshold (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.reloadTimes (Runtime property descriptor)
- items.components.component_constants.DualGun - **DECLARES_PROPERTY** -> items.components.component_constants.DualGun.shootImpulse (Runtime property descriptor)