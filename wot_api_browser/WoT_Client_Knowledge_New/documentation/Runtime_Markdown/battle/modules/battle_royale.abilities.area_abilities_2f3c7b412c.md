# battle_royale.abilities.area_abilities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.area_abilities
- **Objects:** 24
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.area_abilities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/area_abilities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AdaptationHealthRestoreEffectArea", 
    "AreaAbilityVisualizationSystem", 
    "AreaAbilityVisualizer", 
    "CGF", 
    "ComponentProperty", 
    "Math", 
    "ThunderStrike", 
    "ZonesCircle", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.area_abilities.AdaptationHealthRestoreEffectArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HealthRestoreActivated", 
    "Reactions", 
    "ThunderStrikeActivated", 
    "TransformAccess", 
    "VisualizerActivated", 
    "ZonesCircleActivated", 
    "_AreaAbilityVisualizationSystem__applyScale", 
    "_AreaAbilityVisualizationSystem__resizeVisualizer", 
    "checkManualRadius", 
    "resizeHealthRestoreAbilityCircle", 
    "resizeThunderTransform", 
    "resizeZonesCircle", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__applyScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transformComponent, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__resizeVisualizer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visualizer, radius, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.checkManualRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visualizer, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeHealthRestoreAbilityCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visualizer, area, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Store and Purchases

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeThunderTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visualizer, thunderStrike, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeZonesCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visualizer, zonesCircle, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.area_abilities.AreaAbilityVisualizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "areaTransform", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.area_abilities.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.area_abilities.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.area_abilities.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.area_abilities.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.area_abilities.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.area_abilities.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.area_abilities.ThunderStrike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "canBeStoppedRepairKit", 
    "cooldownTime", 
    "damage", 
    "decreaseFactors", 
    "delay", 
    "deployTime", 
    "duration", 
    "isDamageAll", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "shortDescription", 
    "thunderCount", 
    "thunderPeriod", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.area_abilities.ThunderStrike._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.ThunderStrike"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.area_abilities.ThunderStrike._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.ThunderStrike"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_royale.abilities.area_abilities.ZonesCircle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getDescription", 
    "_readConfig", 
    "influenceZone", 
    "radius", 
    "vehicleHeightMultiplier", 
    "zonesCount"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.area_abilities.ZonesCircle._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.ZonesCircle"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.area_abilities.ZonesCircle._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.area_abilities.ZonesCircle"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Resources and Configuration

### battle_royale.abilities.area_abilities.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.abilities.area_abilities.AdaptationHealthRestoreEffectArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.area_abilities.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.area_abilities.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.area_abilities.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.area_abilities.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeZonesCircle (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.update (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.checkManualRadius (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeHealthRestoreAbilityCircle (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeThunderTransform (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__applyScale (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__resizeVisualizer (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ZonesCircle - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ZonesCircle - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.ZonesCircle._getDescription (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ZonesCircle - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.ZonesCircle._readConfig (Runtime class dictionary)
- battle_royale.abilities.area_abilities - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.area_abilities.ThunderStrike - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.ThunderStrike._readConfig (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ThunderStrike - **DECLARES_METHOD** -> battle_royale.abilities.area_abilities.ThunderStrike._prepareDescription (Runtime class dictionary)
- battle_royale.abilities.area_abilities - **IMPORTS** -> Math (Runtime module namespace reference)