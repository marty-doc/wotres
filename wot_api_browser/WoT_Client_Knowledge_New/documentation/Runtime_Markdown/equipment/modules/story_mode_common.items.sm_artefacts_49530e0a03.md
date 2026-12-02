# story_mode_common.items.sm_artefacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/story_mode_common.items.sm_artefacts
- **Objects:** 36
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.items.sm_artefacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/items/sm_artefacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AOENavmeshEquipment", 
    "ArcadeEquipmentConfigReader", 
    "AreaMarkerConfigReader", 
    "AreaOfEffectEquipment", 
    "BaseAbilityEquipment", 
    "DistractionAbilityEquipment", 
    "Equipment", 
    "NavmeshSettingsReader", 
    "ReconAbilityEquipment", 
    "SPGZoneEquipment", 
    "SoftException", 
    "TooltipConfigReader", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.AOENavmeshEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "navmeshGirth", 
    "navmeshHeightTolerance"
  ], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment", 
    "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Graphics and Rendering

### story_mode_common.items.sm_artefacts.AOENavmeshEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.AOENavmeshEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Graphics and Rendering, Resources and Configuration

### story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SHARED_ARCADE_SLOTS", 
    "initArcadeInformation", 
    "readArcadeInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.AreaMarkerConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_MARKER_SLOTS_", 
    "initMarkerInformation", 
    "readMarkerConfig"
  ], 
  "bases": [
    "items.artefacts.BaseMarkerConfigReader"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Interface and HUD, Resources and Configuration

### story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.initMarkerInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaMarkerConfigReader"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Interface and HUD, Resources and Configuration

### story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.readMarkerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaMarkerConfigReader"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Interface and HUD, Resources and Configuration

### story_mode_common.items.sm_artefacts.AreaOfEffectEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_readActionConfig", 
    "_readConfig", 
    "actionsConfig", 
    "applyRadiusVisible", 
    "areaAccurateCollision", 
    "areaColor", 
    "areaColorBlind", 
    "areaLength", 
    "areaRadius", 
    "areaShow", 
    "areaUsedPrefab", 
    "areaVisibleToEnemies", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "attackerType", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "duration", 
    "effects", 
    "explodeDestructible", 
    "lifetime", 
    "longDescription", 
    "longFilterAlert", 
    "markers", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "prepareTime", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "shotEffect", 
    "shotSoundPreDelay", 
    "shotsNumber", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.EffectsConfigReader", 
    "items.artefacts.MarkersConfigReader"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readActionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaOfEffectEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Resources and Configuration

### story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaOfEffectEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Resources and Configuration

### story_mode_common.items.sm_artefacts.BaseAbilityEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_readConfig", 
    "_readPointList", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaUsedPrefab", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "cooldownTime", 
    "detectFromVehicle", 
    "directVisionRadius", 
    "heightAboveBase", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "navmeshGirth", 
    "navmeshHeightTolerance", 
    "observationPoints", 
    "prepareTime", 
    "respawnTime", 
    "shortDescription", 
    "tooltipIdentifiers", 
    "unspotDelay", 
    "visionMinRadius"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.AreaMarkerConfigReader", 
    "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readPointList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.DistractionAbilityEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.DistractionAbilityEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.DistractionAbilityEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.Equipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_readBasicConfig", 
    "checkCompatibilityWithActiveEquipment", 
    "checkCompatibilityWithEquipment", 
    "clientSelector", 
    "cooldownSeconds", 
    "doesDependOnOptionalDevice", 
    "equipmentType", 
    "extraName", 
    "messagePostfix", 
    "offload", 
    "ownerPrefab", 
    "playerMessagesKey", 
    "repeatedStunDurationFactor", 
    "reuseCount", 
    "soundNotification", 
    "stunResistanceDuration", 
    "stunResistanceEffect", 
    "updateVehicleAttrFactorsForAspect", 
    "usagePrefab", 
    "usagePrefabEnemy"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.Equipment._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithActiveEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.Equipment.doesDependOnOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.Equipment.offload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inventoryCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.Equipment.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### story_mode_common.items.sm_artefacts.NavmeshSettingsReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SLOTS", 
    "initNavmeshConfig", 
    "readNavmeshConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### story_mode_common.items.sm_artefacts.NavmeshSettingsReader.initNavmeshConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Graphics and Rendering, XML and Game Configuration

### story_mode_common.items.sm_artefacts.NavmeshSettingsReader.readNavmeshConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Graphics and Rendering, XML and Game Configuration

### story_mode_common.items.sm_artefacts.ReconAbilityEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### story_mode_common.items.sm_artefacts.ReconAbilityEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.ReconAbilityEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.SPGZoneEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "hitPredictionDuration", 
    "yawHitPrediction"
  ], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Maps and Environment

### story_mode_common.items.sm_artefacts.SPGZoneEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.SPGZoneEquipment"
}

**Additional Topics:** Battle Modes and Scenarios, Maps and Environment, Resources and Configuration

### story_mode_common.items.sm_artefacts.SoftException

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

**Additional Topics:** Battle Modes and Scenarios, Logging and Diagnostics

### story_mode_common.items.sm_artefacts.TooltipConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SHARED_TOOLTIPS_CONSUMABLE_SLOTS", 
    "initTooltipInformation", 
    "readTooltipInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.TooltipConfigReader.initTooltipInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.TooltipConfigReader"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### story_mode_common.items.sm_artefacts.TooltipConfigReader.readTooltipInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.items.sm_artefacts.TooltipConfigReader"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

## Relationships

- story_mode_common.items.sm_artefacts.AreaMarkerConfigReader - **INHERITS** -> items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaMarkerConfigReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AreaMarkerConfigReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AOENavmeshEquipment - **INHERITS** -> items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AOENavmeshEquipment - **INHERITS** -> story_mode_common.items.sm_artefacts.NavmeshSettingsReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AOENavmeshEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.AOENavmeshEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts - **IMPORTS** -> items._xml (Runtime module namespace reference)
- story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.NavmeshSettingsReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.NavmeshSettingsReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.NavmeshSettingsReader.readNavmeshConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.NavmeshSettingsReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.NavmeshSettingsReader.initNavmeshConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **INHERITS** -> items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **INHERITS** -> story_mode_common.items.sm_artefacts.NavmeshSettingsReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readPointList (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment._readBasicConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment.extraName (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment.offload (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.ReconAbilityEquipment - **INHERITS** -> story_mode_common.items.sm_artefacts.BaseAbilityEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.ReconAbilityEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.ReconAbilityEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- story_mode_common.items.sm_artefacts.TooltipConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.TooltipConfigReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.TooltipConfigReader.initTooltipInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.TooltipConfigReader - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.TooltipConfigReader.readTooltipInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.SPGZoneEquipment - **INHERITS** -> items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.SPGZoneEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.SPGZoneEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.EffectsConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.MarkersConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readActionConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.DistractionAbilityEquipment - **INHERITS** -> story_mode_common.items.sm_artefacts.BaseAbilityEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.DistractionAbilityEquipment - **DECLARES_METHOD** -> story_mode_common.items.sm_artefacts.DistractionAbilityEquipment._readConfig (Runtime class dictionary)