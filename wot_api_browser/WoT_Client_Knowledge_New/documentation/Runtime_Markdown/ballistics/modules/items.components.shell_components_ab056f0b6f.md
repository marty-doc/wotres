# items.components.shell_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/items.components.shell_components
- **Objects:** 20
- **Updated:** 2026-12-02 11:20:10

## Objects

### items.components.shell_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/shell_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ArmorPiercingType", 
    "DEFAULT_ENABLE_TRACE_RICOCHET", 
    "DamageAbsorptionTypeToLabel", 
    "HighExplosiveImpactParams", 
    "HighExplosiveType", 
    "HollowChargeType", 
    "Optional", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "Set", 
    "ShellType", 
    "SmokeType", 
    "Stun", 
    "Tuple", 
    "Union", 
    "ZERO_FLOAT", 
    "ZERO_TUPLE2", 
    "absolute_import", 
    "createShellType"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.ArmorPiercingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "enableTraceRicochet", 
    "mechanics", 
    "nonPiercingArmorDamage", 
    "normalizationAngle", 
    "protectFromDirectHits", 
    "ricochetAngleCos"
  ], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.DEFAULT_ENABLE_TRACE_RICOCHET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Penetration and Ricochets

### items.components.shell_components.HighExplosiveImpactParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "armorDamage", 
    "coneAngleCos", 
    "damageAbsorptionType", 
    "deviceDamage", 
    "hasSplash", 
    "isActive", 
    "piercingSpalls", 
    "radius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.HighExplosiveType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "armorSpalls", 
    "blastWave", 
    "explosionDamageAbsorptionFactor", 
    "explosionDamageFactor", 
    "explosionEdgeDamageFactor", 
    "explosionRadius", 
    "impacts", 
    "maxDamage", 
    "mechanics", 
    "obstaclePenetration", 
    "protectFromDirectHits", 
    "protectFromIndirectHits", 
    "shellFragments", 
    "shellFragmentsDamageAbsorptionFactor", 
    "shieldPenetration"
  ], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.HighExplosiveType.impacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shell_components.HighExplosiveType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.HollowChargeType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "enableTraceRicochet", 
    "mechanics", 
    "nonPiercingArmorDamage", 
    "piercingPowerLossFactorByDistance", 
    "protectFromDirectHits", 
    "ricochetAngleCos"
  ], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.SHELL_MECHANICS_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.SHELL_TYPES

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Set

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
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shell_components.Set"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.ShellType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.SmokeType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Stun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "damageDurationCoeff", 
    "damageEffectCoeff", 
    "guaranteedStunDuration", 
    "guaranteedStunEffect", 
    "stunDuration", 
    "stunFactor", 
    "stunRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Tuple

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.shell_components.Tuple"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.ZERO_FLOAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.shell_components.createShellType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- items.components.shell_components.ArmorPiercingType - **INHERITS** -> items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- items.components.shell_components.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- items.components.shell_components.Set - **DECLARES_METHOD** -> items.components.shell_components.Set._gorg (Runtime class dictionary)
- items.components.shell_components.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shell_components.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.shell_components.Tuple - **DECLARES_METHOD** -> items.components.shell_components.Tuple._gorg (Runtime class dictionary)
- items.components.shell_components.HighExplosiveImpactParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shell_components.HollowChargeType - **INHERITS** -> items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.SmokeType - **INHERITS** -> items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.HighExplosiveType - **INHERITS** -> items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.HighExplosiveType - **DECLARES_PROPERTY** -> items.components.shell_components.HighExplosiveType.impacts (Runtime property descriptor)
- items.components.shell_components.Stun - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.shell_components.ShellType - **INHERITS** -> __builtin__.object (Runtime class __bases__)