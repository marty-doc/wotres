# visual_script.contexts.perks_context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/visual_script.contexts.perks_context
- **Objects:** 133
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.contexts.perks_context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/contexts/perks_context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CrewContext", 
    "OnInnerDeviceWasCrit", 
    "OnTankmanStatusChanged", 
    "OnVehicleAssistIncrease", 
    "OnVehicleBlockDamage", 
    "OnVehicleEquipmentActivated", 
    "OnVehicleInRange", 
    "OnVehicleRadioDistanceChange", 
    "OnVehicleShotDamagedEnemyVehicle", 
    "OnVehicleTotalDamageDealtIncrease", 
    "OnWitnessEnemyDamaged", 
    "PerkContext", 
    "PerkNotifyState", 
    "PerkState", 
    "SLOT_TYPE", 
    "VScriptContext", 
    "VScriptEnum", 
    "absolute_import", 
    "lzip", 
    "vse_context_effect_forward_event", 
    "vse_forward_event", 
    "vse_func_call", 
    "vse_get_property", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.CrewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getIsActive", 
    "needTankmanUpdate", 
    "setAmmoChangeFactorForVehicle", 
    "tankmanStatusChangedEffect"
  ], 
  "bases": [
    "visual_script.contexts.perks_context.PerkContext"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.CrewContext.getIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.CrewContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.CrewContext.needTankmanUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.CrewContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.CrewContext.setAmmoChangeFactorForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.CrewContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.CrewContext.tankmanStatusChangedEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Documentation:**

tankmanStatusChangedEffect

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.CrewContext"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnInnerDeviceWasCrit(modulesCount,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modulesCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnInnerDeviceWasCrit object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnInnerDeviceWasCrit object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit.modulesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnTankmanStatusChanged

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

tankmanStatusChangedEffect(tmanIdx,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "tmanIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnTankmanStatusChanged._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnTankmanStatusChanged._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new tankmanStatusChangedEffect object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnTankmanStatusChanged._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new tankmanStatusChangedEffect object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnTankmanStatusChanged.tmanIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleAssistIncrease

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleAssistIncrease(assistPoints,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "assistPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleAssistIncrease._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleAssistIncrease._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleAssistIncrease object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleAssistIncrease._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleAssistIncrease object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleAssistIncrease.assistPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleBlockDamage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleBlockDamage(blockedDamage,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "blockedDamage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleBlockDamage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleBlockDamage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleBlockDamage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleBlockDamage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleBlockDamage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleBlockDamage.blockedDamage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleEquipmentActivated(cooldownEquipmentIndex, cooldownEquipmentName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownEquipmentIndex", 
    "cooldownEquipmentName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleEquipmentActivated object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleEquipmentActivated object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleInRange(targetTeam, targetClass, enabled)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "targetClass", 
    "targetTeam"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleInRange object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleInRange object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange.targetClass

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleInRange.targetTeam

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleRadioDistanceChange(radioDistance,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "radioDistance"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleRadioDistanceChange object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleRadioDistanceChange object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange.radioDistance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleShotDamagedEnemyVehicle(targetId,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "targetId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleShotDamagedEnemyVehicle object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleShotDamagedEnemyVehicle object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle.targetId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnVehicleTotalDamageDealtIncrease(totalDamageDealt,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "totalDamageDealt"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnVehicleTotalDamageDealtIncrease object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnVehicleTotalDamageDealtIncrease object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease.totalDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OnWitnessEnemyDamaged(targetID,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OnWitnessEnemyDamaged object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OnWitnessEnemyDamaged object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged.targetID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "OnArenaOnBattleStart", 
    "OnEnemyDetected", 
    "OnInnerDeviceWasCrit", 
    "OnNoDamageShot", 
    "OnPerkRestarted", 
    "OnVehicleAssistIncrease", 
    "OnVehicleBlockDamage", 
    "OnVehicleChangeHealth", 
    "OnVehicleChangeShellsByClient", 
    "OnVehicleClipReload", 
    "OnVehicleDamageByEnemy", 
    "OnVehicleDeviceHealed", 
    "OnVehicleDeviceWasCrit", 
    "OnVehicleEquipmentActivated", 
    "OnVehicleEquipmentSwap", 
    "OnVehicleFireStarted", 
    "OnVehicleFireStopped", 
    "OnVehicleGunReloadFinished", 
    "OnVehicleInRange", 
    "OnVehicleOnTargetCrit", 
    "OnVehicleOnTargetKilled", 
    "OnVehicleRadioDistanceChange", 
    "OnVehicleShoot", 
    "OnVehicleShotDamagedEnemyVehicle", 
    "OnVehicleSixthSenseActivate", 
    "OnVehicleStartFwdMoving", 
    "OnVehicleStartMoving", 
    "OnVehicleStopFwdMoving", 
    "OnVehicleStopMoving", 
    "OnVehicleStun", 
    "OnVehicleStunOff", 
    "OnVehicleTankmanHealed", 
    "OnVehicleTankmanWasCrit", 
    "OnVehicleTotalDamageDealtIncrease", 
    "OnWitnessEnemyDamaged", 
    "addFactorModifier", 
    "dropAllPerkModifiers", 
    "getArena", 
    "getLevel", 
    "getPerkID", 
    "getSelf", 
    "getVehicle", 
    "getVehicleID", 
    "notifyOnClient", 
    "notifyOnClientRibbon", 
    "onVehicleDamageReceived", 
    "perkID", 
    "perkLevel", 
    "removeFactorModifiers", 
    "scopeID", 
    "setPerkLevel", 
    "vehicleID"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnArenaOnBattleStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnArenaOnBattleStart

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnEnemyDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnEnemyDetected

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnInnerDeviceWasCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnInnerDeviceWasCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnNoDamageShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnNoDamageShot

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnPerkRestarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnPerkRestarted

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnVehicleAssistIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleAssistIncrease

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleBlockDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleBlockDamage

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleChangeHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleChangeHealth

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleChangeShellsByClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleChangeShellsByClient

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnVehicleClipReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleClipReload

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleDamageByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleDamageByEnemy

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceHealed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleDeviceHealed

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceWasCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleDeviceWasCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleEquipmentActivated

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentSwap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleEquipmentSwap

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleFireStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleFireStarted

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleFireStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleFireStopped

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleGunReloadFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleGunReloadFinished

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Turrets and Guns, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleInRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleInRange

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleOnTargetCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleOnTargetKilled

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleRadioDistanceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleRadioDistanceChange

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleShoot

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleShotDamagedEnemyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleShotDamagedEnemyVehicle

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleSixthSenseActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleSixthSenseActivate

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleStartFwdMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStartFwdMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleStartMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStartMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleStopFwdMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStopFwdMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleStopMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStopMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStun

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleStunOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStunOff

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanHealed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleTankmanHealed

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanWasCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleTankmanWasCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.OnVehicleTotalDamageDealtIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleTotalDamageDealtIncrease

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.OnWitnessEnemyDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnWitnessEnemyDamaged

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.addFactorModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.dropAllPerkModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.getArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.getPerkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.getVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.notifyOnClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.PerkContext.notifyOnClientRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.PerkContext.onVehicleDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

onVehicleDamageReceived

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script.contexts.perks_context.PerkContext.perkID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.perkLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.removeFactorModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.scopeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.setPerkLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkContext.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.PerkNotifyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.PerkNotifyState.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkNotifyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.PerkNotifyState.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.PerkNotifyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.PerkState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptContext._is_sub_class_of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cls_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptContext._vse_aspect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.VScriptContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptContext.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.lzip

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.vse_context_effect_forward_event

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, argsSpecs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.vse_forward_event

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, argsSpecs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script.contexts.perks_context.vse_func_call

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (res, args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script.contexts.perks_context.vse_get_property

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

## Relationships

- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle.targetId (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext - **INHERITS** -> visual_script.contexts.perks_context.PerkContext (Runtime class __bases__)
- visual_script.contexts.perks_context.CrewContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.CrewContext.setAmmoChangeFactorForVehicle (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.CrewContext.tankmanStatusChangedEffect (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.CrewContext.getIsActive (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.CrewContext.needTankmanUpdate (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context.VScriptContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptContext - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.contexts.perks_context.VScriptContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleEquipmentActivated._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentIndex (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleEquipmentActivated._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleEquipmentActivated._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentName (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleBlockDamage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleBlockDamage - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleBlockDamage._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleBlockDamage - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleBlockDamage._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleBlockDamage - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleBlockDamage._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleBlockDamage - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleBlockDamage.blockedDamage (Runtime property descriptor)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnWitnessEnemyDamaged._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnWitnessEnemyDamaged.targetID (Runtime property descriptor)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnWitnessEnemyDamaged._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnWitnessEnemyDamaged._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleAssistIncrease.assistPoints (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleAssistIncrease._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleAssistIncrease._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleAssistIncrease._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleInRange - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleInRange._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleInRange.enabled (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleInRange - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleInRange.targetTeam (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleInRange - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleInRange._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleInRange._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleInRange.targetClass (Runtime property descriptor)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnInnerDeviceWasCrit._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnInnerDeviceWasCrit._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnInnerDeviceWasCrit._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnInnerDeviceWasCrit.modulesCount (Runtime property descriptor)
- visual_script.contexts.perks_context.OnTankmanStatusChanged - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnTankmanStatusChanged - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnTankmanStatusChanged._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnTankmanStatusChanged - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnTankmanStatusChanged.tmanIdx (Runtime property descriptor)
- visual_script.contexts.perks_context.OnTankmanStatusChanged - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnTankmanStatusChanged._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnTankmanStatusChanged - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnTankmanStatusChanged._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease.totalDamageDealt (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleStopFwdMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnEnemyDetected (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleStartMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.PerkContext.vehicleID (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleSixthSenseActivate (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleStunOff (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.getArena (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleShoot (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleChangeShellsByClient (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetKilled (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.getVehicle (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.PerkContext.perkLevel (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleInRange (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnInnerDeviceWasCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleBlockDamage (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.dropAllPerkModifiers (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleChangeHealth (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentSwap (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.getLevel (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleAssistIncrease (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.setPerkLevel (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnPerkRestarted (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleGunReloadFinished (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.getPerkID (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleClipReload (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceWasCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanWasCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnArenaOnBattleStart (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleFireStarted (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.removeFactorModifiers (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleShotDamagedEnemyVehicle (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentActivated (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnWitnessEnemyDamaged (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleDamageByEnemy (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.notifyOnClient (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.onVehicleDamageReceived (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.getVehicleID (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleStartFwdMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanHealed (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.PerkContext.perkID (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceHealed (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.getSelf (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleStun (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleRadioDistanceChange (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.PerkContext.scopeID (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnNoDamageShot (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleFireStopped (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.notifyOnClientRibbon (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleStopMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.OnVehicleTotalDamageDealtIncrease (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkContext.addFactorModifier (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context.VScriptEnum - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum - **DECLARES_METHOD** -> visual_script.contexts.perks_context.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script.contexts.perks_context.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange - **DECLARES_PROPERTY** -> visual_script.contexts.perks_context.OnVehicleRadioDistanceChange.radioDistance (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange - **DECLARES_METHOD** -> visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkNotifyState - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.contexts.perks_context.PerkNotifyState - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkNotifyState.vs_name (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkNotifyState - **DECLARES_METHOD** -> visual_script.contexts.perks_context.PerkNotifyState.vs_enum (Runtime class dictionary)