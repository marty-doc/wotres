# items.artefacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.artefacts
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:04

## Objects

### items.artefacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/artefacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 171, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AdditiveBattleBooster", 
    "Afterburning", 
    "Any", 
    "AoeEffects", 
    "ArcadeEquipmentConfigReader", 
    "AreaMarkerConfigReader", 
    "AreaOfEffectEquipment", 
    "AreaShow", 
    "ArenaAimLimits", 
    "Artefact", 
    "ArtilleryConfigReader", 
    "AttackArtilleryFortEquipment", 
    "AttackBomberEquipment", 
    "AttrsOperation", 
    "BaseMarkerConfigReader", 
    "BasicItem", 
    "Bomber", 
    "BomberConfigReader", 
    "BuffConfigReader", 
    "CGFEquipmentItem", 
    "CamouflageNet", 
    "Circle", 
    "CommonXmlSectionReader", 
    "ConsumableArtillery", 
    "ConsumableBomber", 
    "ConsumableInspire", 
    "ConsumableRecon", 
    "ConsumableSmoke", 
    "CooldownConsumableConfigReader", 
    "CountableConsumableConfigReader", 
    "DOTParams", 
    "DataSection", 
    "Dict", 
    "DowngradeInfo", 
    "DynComponentsGroupEquipment", 
    "DynamicEquipment", 
    "EffectsConfigReader", 
    "Enum", 
    "EpicArtillery", 
    "EpicBomber", 
    "EpicEmptySlot", 
    "EpicInspire", 
    "EpicRecon", 
    "EpicSmoke", 
    "Equipment", 
    "ExportParamsTag", 
    "Extinguisher", 
    "ExtraHealthReserve", 
    "FLAvatarStealthRadar", 
    "FLPassiveEngineering", 
    "FLRegenerationKit", 
    "FactorBattleBooster", 
    "FactorSkillBattleBooster", 
    "FortConsumableInspire", 
    "FrontLineMinefield", 
    "Fuel", 
    "GroupSkillProcessorArgs", 
    "Grousers", 
    "HOTParams", 
    "HealPointConfigReader", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ITEM_OPERATION", 
    "ImprovedConfiguration", 
    "InspireConfigReader", 
    "InvisibilityBattleBooster", 
    "LOG_DEBUG_DEV", 
    "LastEffortBattleBooster", 
    "LevelBasedVisualScriptEquipment", 
    "LevelsFactor", 
    "List", 
    "LowNoiseTracks", 
    "MAX_SKILL_LEVEL", 
    "Marker", 
    "Markers", 
    "MarkersConfigReader", 
    "MineParams", 
    "Minefield", 
    "NamedTuple", 
    "OPT_DEV_TYPE_TAG", 
    "Optional", 
    "OptionalDevice", 
    "OrderTypes", 
    "PREDEFINED_HEAL_GROUPS", 
    "PassiveConsumable", 
    "PassiveEngineering", 
    "PedantBattleBooster", 
    "PlaneConfigReader", 
    "PoiArtilleryEquipment", 
    "PoiIlluminationFlareEquipment", 
    "PoiRadarEquipment", 
    "PointVisualScriptEquipment", 
    "RageArtillery", 
    "RageBomber", 
    "RageEquipmentConfigReader", 
    "ReconConfigReader", 
    "RemovedRpmLimiter", 
    "Repairkit", 
    "RotationMechanisms", 
    "SERVER_TICK_LENGTH", 
    "Set", 
    "SharedCooldownConsumableConfigReader", 
    "SixthSenseBattleBooster", 
    "SkillEquipment", 
    "SkillProcessorArgs", 
    "SlotCategories", 
    "Smoke", 
    "SmokeConfigReader", 
    "SoftException", 
    "StaticOptionalDevice", 
    "Stereoscope", 
    "StillVehicleOptionalDevice", 
    "Stimulator", 
    "SupplySlotFilter", 
    "TTC_TOOLTIP_SECTIONS", 
    "TooltipConfigReader", 
    "Tuple", 
    "UpgradableExtraHealthReserve", 
    "UpgradableImprovedConfiguration", 
    "UpgradableItem", 
    "UpgradableLowNoiseTracks", 
    "UpgradableRotationMechanisms", 
    "UpgradableStaticDevice", 
    "UpgradeInfo", 
    "UpgradedExtraHealthReserve", 
    "UpgradedImprovedConfiguration", 
    "UpgradedItem", 
    "UpgradedLowNoiseTracks", 
    "UpgradedRotationMechanisms", 
    "UpgradedStaticDevice", 
    "VEHICLE_TTC_ASPECTS", 
    "Vector3", 
    "VehicleDescriptor", 
    "VehicleFactorsXmlReader", 
    "VehicleFilter", 
    "VisualScriptEquipment", 
    "_APPLICATION_POSITION_KEY", 
    "_ArtefactFilter", 
    "_OptionalDeviceFilter", 
    "_readPriceForOperation", 
    "_readReuseParams", 
    "_readStun", 
    "_readTags", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "division", 
    "findall", 
    "getVehicleFilters", 
    "i18n", 
    "importClass", 
    "items", 
    "listvalues", 
    "nations", 
    "os", 
    "readKpi", 
    "readVisualScriptSection", 
    "shared_components", 
    "unique", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### items.artefacts.AdditiveBattleBooster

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

### items.artefacts.AdditiveBattleBooster._readLevelConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AdditiveBattleBooster"
}

### items.artefacts.AdditiveBattleBooster._updateVehicleAttrFactorsImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, levelParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AdditiveBattleBooster"
}

### items.artefacts.Afterburning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_readConfig", 
    "consumeSeconds", 
    "deploySeconds", 
    "enginePowerFactor", 
    "maxSpeedFactor", 
    "rechargeSeconds", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Afterburning._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Afterburning"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Afterburning.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Afterburning"
}

**Additional Topics:** Vehicles

### items.artefacts.AoeEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTION", 
    "POSTSTART", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### items.artefacts.AreaMarkerConfigReader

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

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.AreaMarkerConfigReader.initMarkerInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AreaMarkerConfigReader"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.AreaMarkerConfigReader.readMarkerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AreaMarkerConfigReader"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.AreaOfEffectEquipment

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

**Additional Topics:** Visual Effects

### items.artefacts.AreaOfEffectEquipment._readActionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AreaOfEffectEquipment"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.AreaOfEffectEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AreaOfEffectEquipment"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.Artefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_Artefact__archetype", 
    "_Artefact__artefactFilter", 
    "_Artefact__tooltipSection", 
    "_Artefact__vehicleFilter", 
    "_exportParams", 
    "_getExportParamsDict", 
    "_groupName", 
    "_readBasicConfig", 
    "_readConfig", 
    "_readExportParams", 
    "_readWeight", 
    "_vehWeightFraction", 
    "_weight", 
    "archetype", 
    "checkCompatibilityWithActiveOther", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithOther", 
    "checkCompatibilityWithVehicle", 
    "compatibleNations", 
    "extraName", 
    "getVehicleFilter", 
    "groupName", 
    "icon", 
    "iconName", 
    "init", 
    "isAvatarEquipment", 
    "isImproved", 
    "kpi", 
    "price", 
    "removable", 
    "removeItem", 
    "showInShop", 
    "tooltipParams", 
    "tooltipSection", 
    "updatePrice", 
    "updateVehicleAttrFactorsForAspect", 
    "weightOnVehicle"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

### items.artefacts.Artefact._getExportParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exportTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Artefact._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Artefact._readExportParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact._readWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.archetype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithActiveOther

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts.Artefact.checkCompatibilityWithOther

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Vehicles

### items.artefacts.Artefact.compatibleNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.getVehicleFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Vehicles

### items.artefacts.Artefact.groupName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.isAvatarEquipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Entities and Components

### items.artefacts.Artefact.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.tooltipParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.tooltipSection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.artefacts.Artefact.updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPrice, showInShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Vehicles

### items.artefacts.Artefact.weightOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Artefact"
}

**Additional Topics:** Vehicles

### items.artefacts.AttackArtilleryFortEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AttackArtilleryFortEquipment__readDamageVehicleAction", 
    "_readConfig", 
    "enemyAreaColor", 
    "enemyAreaColorBlind", 
    "maxDamage"
  ], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment"
  ]
}

**Additional Topics:** Aiming and Accuracy

### items.artefacts.AttackArtilleryFortEquipment._AttackArtilleryFortEquipment__readDamageVehicleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AttackArtilleryFortEquipment"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Vehicles

### items.artefacts.AttackArtilleryFortEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AttackArtilleryFortEquipment"
}

**Additional Topics:** Aiming and Accuracy, Resources and Configuration

### items.artefacts.AttrsOperation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "MUL", 
    "_DEFAULT_VALUES", 
    "_OPERATIONS", 
    "updateDictWithAttribute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### items.artefacts.AttrsOperation.updateDictWithAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (attrsDict, attrName, opType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.AttrsOperation"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### items.artefacts.BaseMarkerConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MARKER_SLOTS_", 
    "initMarkerInformation", 
    "readMarkerConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.BaseMarkerConfigReader.initMarkerInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.BaseMarkerConfigReader"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.BaseMarkerConfigReader.readMarkerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.BaseMarkerConfigReader"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.BasicItem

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

### items.artefacts.BasicItem._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.shortUserString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.Bomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombingMask", 
    "bombsNumber", 
    "consumeAmmo", 
    "cooldownTime", 
    "delay", 
    "deployTime", 
    "gravity", 
    "heights", 
    "influenceZone", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.BomberConfigReader"
  ]
}

### items.artefacts.Bomber._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Bomber"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.BuffConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BUFF_SLOTS", 
    "initBuffSlots", 
    "readBuffConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### items.artefacts.BuffConfigReader.initBuffSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.BuffConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.BuffConfigReader.readBuffConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.BuffConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.CGFEquipmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "durationSeconds", 
    "filters", 
    "prefab"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.CGFEquipmentItem._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CGFEquipmentItem"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.CamouflageNet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_checkAspect", 
    "competesBy", 
    "extraName", 
    "invisibilityAttr", 
    "invisibilityBonusName", 
    "transformFactors", 
    "updateFactorsDictWithTransformed"
  ], 
  "bases": [
    "items.artefacts.StillVehicleOptionalDevice"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.artefacts.CamouflageNet._checkAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CamouflageNet"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.artefacts.CamouflageNet.competesBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.CamouflageNet"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.artefacts.CamouflageNet.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CamouflageNet"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.artefacts.CamouflageNet.transformFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CamouflageNet"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.artefacts.CamouflageNet.updateFactorsDictWithTransformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factorsDict, transformedFactors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CamouflageNet"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.artefacts.CommonXmlSectionReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CommonXmlSectionReader__createReaders", 
    "read"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.artefacts.CommonXmlSectionReader._CommonXmlSectionReader__createReaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dictInstance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CommonXmlSectionReader"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.artefacts.CommonXmlSectionReader.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, subsection_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CommonXmlSectionReader"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.artefacts.CountableConsumableConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CONSUMABLE_SLOTS", 
    "initCountableConsumableSlots", 
    "readCountableConsumableConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### items.artefacts.CountableConsumableConfigReader.initCountableConsumableSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CountableConsumableConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.CountableConsumableConfigReader.readCountableConsumableConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.CountableConsumableConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.DOTParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_readConfig", 
    "attackReasonID", 
    "canDie", 
    "damagePerTick", 
    "groupID", 
    "restoreHealth", 
    "tickInterval"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.DOTParams._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DOTParams"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.DynamicEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_config", 
    "_readConfig", 
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl", 
    "configContainCrewLevelIncrease", 
    "doesDependOnOptionalDevice", 
    "getLevelIDForVehicle", 
    "getLevelParamsForDevice", 
    "updateVehicleAttrFactorsForAspect", 
    "updateVehicleAttrFactorsForLevel"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.DynamicEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.DynamicEquipment._readLevelConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.DynamicEquipment._updateVehicleAttrFactorsImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, levelParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Vehicles

### items.artefacts.DynamicEquipment.configContainCrewLevelIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### items.artefacts.DynamicEquipment.doesDependOnOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.getLevelIDForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Vehicles

### items.artefacts.DynamicEquipment.getLevelParamsForDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionalDevice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, _, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Vehicles

### items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, levelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.DynamicEquipment"
}

**Additional Topics:** Vehicles

### items.artefacts.EffectsConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EFFECTS_SLOTS_", 
    "_readEffect", 
    "_readSequencesConfig", 
    "initEffectsInformation", 
    "readEffectConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.EffectsConfigReader._readEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.EffectsConfigReader._readSequencesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.EffectsConfigReader.initEffectsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.EffectsConfigReader.readEffectConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Enum"
}

### items.artefacts.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Enum"
}

### items.artefacts.EpicArtillery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableArtillery"
  ]
}

**Additional Topics:** Aiming and Accuracy

### items.artefacts.EpicBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableBomber"
  ]
}

### items.artefacts.EpicInspire

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "selfIncreaseFactors"
  ], 
  "bases": [
    "items.artefacts.ConsumableInspire"
  ]
}

### items.artefacts.EpicInspire._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.EpicInspire"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.EpicRecon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableRecon"
  ]
}

### items.artefacts.EpicSmoke

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableSmoke"
  ]
}

**Additional Topics:** Visual Effects

### items.artefacts.Extinguisher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_readConfig", 
    "autoactivate", 
    "fireStartingChanceFactor", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Extinguisher._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Extinguisher"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Extinguisher.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Extinguisher"
}

**Additional Topics:** Vehicles

### items.artefacts.FLAvatarStealthRadar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_readConfig", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "deployTime", 
    "detectionTime", 
    "disableAllyDamage", 
    "duration", 
    "inactivationDelay", 
    "increaseFactors", 
    "longDescription", 
    "longFilterAlert", 
    "overridableFactors", 
    "passiveCircularVisionRadius", 
    "prepareTime", 
    "radius", 
    "readOverFactorsFromConfig", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.CooldownConsumableConfigReader", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.InspireConfigReader"
  ]
}

**Additional Topics:** Entities and Components

### items.artefacts.FLAvatarStealthRadar._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.FLAvatarStealthRadar"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### items.artefacts.FLAvatarStealthRadar.readOverFactorsFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.FLAvatarStealthRadar"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### items.artefacts.FLPassiveEngineering

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.PassiveEngineering"
  ]
}

### items.artefacts.FLRegenerationKit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_readConfig", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "disableAllyDamage", 
    "expireByDamageReceived", 
    "longDescription", 
    "longFilterAlert", 
    "prepareTime", 
    "resupplyHealthPointsFactor", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.TooltipConfigReader"
  ]
}

### items.artefacts.FLRegenerationKit._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.FLRegenerationKit"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.FactorBattleBooster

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

### items.artefacts.FactorBattleBooster._readLevelConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.FactorBattleBooster"
}

### items.artefacts.FactorBattleBooster._updateVehicleAttrFactorsImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, levelParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.FactorBattleBooster"
}

### items.artefacts.FortConsumableInspire

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableInspire"
  ]
}

### items.artefacts.FrontLineMinefield

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombsNumber", 
    "bombsPattern", 
    "mineParams", 
    "noOwner"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.CooldownConsumableConfigReader"
  ]
}

### items.artefacts.FrontLineMinefield._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.FrontLineMinefield"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Grousers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "rollingFrictionFactor", 
    "rotationFactor", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.Grousers._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Grousers"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Grousers.updateVehicleDescrAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Grousers"
}

**Additional Topics:** Vehicles

### items.artefacts.HOTParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_readConfig", 
    "healCrew", 
    "healDevices", 
    "healGroup", 
    "healPerTick", 
    "tickInterval"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.HOTParams._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.HOTParams"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.artefacts.InspireConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_INSPIRE_SLOTS", 
    "initInspireSlots", 
    "readInspireConfig"
  ], 
  "bases": [
    "items.artefacts.BuffConfigReader"
  ]
}

**Additional Topics:** Resources and Configuration

### items.artefacts.InspireConfigReader.initInspireSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.InspireConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.InspireConfigReader.readInspireConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.InspireConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.InvisibilityBattleBooster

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

### items.artefacts.InvisibilityBattleBooster._readLevelConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.InvisibilityBattleBooster"
}

### items.artefacts.InvisibilityBattleBooster._updateVehicleAttrFactorsImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, levelParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.InvisibilityBattleBooster"
}

### items.artefacts.LastEffortBattleBooster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_readConfig", 
    "chanceToHitPerLevel", 
    "durationPerLevel", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.SkillEquipment"
  ]
}

### items.artefacts.LastEffortBattleBooster._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.LastEffortBattleBooster"
}

### items.artefacts.LastEffortBattleBooster.updateCrewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.LastEffortBattleBooster"
}

**Additional Topics:** Crew and Skills

### items.artefacts.LevelBasedVisualScriptEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LEVEL_BASED_SLOTS", 
    "_readConfig", 
    "getRadiusBasedOnSkillLevel"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### items.artefacts.LevelBasedVisualScriptEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.LevelBasedVisualScriptEquipment"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.LevelBasedVisualScriptEquipment.getRadiusBasedOnSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.LevelBasedVisualScriptEquipment"
}

**Additional Topics:** Crew and Skills

### items.artefacts.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills

### items.artefacts.Marker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_sectionName", 
    "_validate", 
    "name", 
    "readConfig", 
    "textColor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### items.artefacts.Marker._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Marker"
}

**Additional Topics:** Battle Interface and HUD, Security and Validation

### items.artefacts.Marker.readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Marker"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration

### items.artefacts.MineParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_readConfig", 
    "activationDelay", 
    "damage", 
    "destroyMyMinesOverlappingAlliedMines", 
    "directDetectionTypes", 
    "influenceType", 
    "lifetime", 
    "resistAllyDamage", 
    "shell", 
    "shellLowDamage", 
    "triggerDepth", 
    "triggerHeight", 
    "triggerRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.MineParams._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.MineParams"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.Minefield

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "disableAllyDamage", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "mineParams", 
    "noOwner", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.CountableConsumableConfigReader"
  ]
}

### items.artefacts.Minefield._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Minefield"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.OPT_DEV_TYPE_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "checkTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.OPT_DEV_TYPE_TAG.checkTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OPT_DEV_TYPE_TAG"
}

### items.artefacts.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts.OptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_defineFactorFor", 
    "_isModernized", 
    "_isUpgradable", 
    "_isUpgraded", 
    "_overridableFactors", 
    "_readBasicConfig", 
    "_readCategories", 
    "_readSpecFactorsFromConfig", 
    "_readTier", 
    "_tier", 
    "_tierlessName", 
    "canUseDemountKit", 
    "categories", 
    "defineActiveLevel", 
    "defineActiveValueForSpecFactor", 
    "extraName", 
    "groupName", 
    "isDeluxe", 
    "isModernized", 
    "isRegular", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "tier", 
    "tierlessName", 
    "updateVehicleAttrFactorsForAspect", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### items.artefacts.OptionalDevice._defineFactorFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readSpecFactorsFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.defineActiveLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.defineActiveValueForSpecFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.groupName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.tier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.tierlessName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.updateVehicleDescrAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.OptionalDevice"
}

**Additional Topics:** Vehicles

### items.artefacts.PassiveConsumable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_readConfig", 
    "longDescription", 
    "longFilterAlert", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader"
  ]
}

### items.artefacts.PassiveConsumable._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.PassiveConsumable"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.PassiveEngineering

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_readConfig", 
    "captureBlockBonusTime", 
    "captureSpeedFactor", 
    "captureStopping", 
    "longDescription", 
    "longFilterAlert", 
    "resupplyCooldownFactor", 
    "resupplyShellsFactor", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader"
  ]
}

### items.artefacts.PassiveEngineering._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.PassiveEngineering"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.PedantBattleBooster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "ammoBayHealthFactor", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.SkillEquipment"
  ]
}

### items.artefacts.PedantBattleBooster._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.PedantBattleBooster"
}

### items.artefacts.PedantBattleBooster.updateCrewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.PedantBattleBooster"
}

**Additional Topics:** Crew and Skills

### items.artefacts.PoiRadarEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "duration"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### items.artefacts.PoiRadarEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.PoiRadarEquipment"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.PointVisualScriptEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isActivationConfirmed"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### items.artefacts.PointVisualScriptEquipment.isActivationConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.PointVisualScriptEquipment"
}

### items.artefacts.RageEquipmentConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RAGE_EQUIPMENT_SLOTS", 
    "initRageEquipmentSlots", 
    "readRageEquipmentConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### items.artefacts.RageEquipmentConfigReader.initRageEquipmentSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.RageEquipmentConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.RageEquipmentConfigReader.readRageEquipmentConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.RageEquipmentConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.ReconConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RECON_SLOTS", 
    "_ReconConfigReader__readEntitiesToSearch", 
    "initReconSlots", 
    "readReconConfig"
  ], 
  "bases": [
    "items.artefacts.PlaneConfigReader"
  ]
}

**Additional Topics:** Resources and Configuration

### items.artefacts.ReconConfigReader._ReconConfigReader__readEntitiesToSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.ReconConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.ReconConfigReader.initReconSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.ReconConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.ReconConfigReader.readReconConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.ReconConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.RemovedRpmLimiter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_readConfig", 
    "engineHpLossPerSecond", 
    "enginePowerFactor", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.RemovedRpmLimiter._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.RemovedRpmLimiter"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.RemovedRpmLimiter.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.RemovedRpmLimiter"
}

**Additional Topics:** Vehicles

### items.artefacts.Repairkit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "bonusValue"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Repairkit._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Repairkit"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling

### items.artefacts.Set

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

### items.artefacts.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Set"
}

### items.artefacts.SharedCooldownConsumableConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SHARED_COOLDOWN_CONSUMABLE_SLOTS", 
    "_readCooldownFactors", 
    "initSharedCooldownConsumableSlots", 
    "readSharedCooldownConsumableConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### items.artefacts.SharedCooldownConsumableConfigReader._readCooldownFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SharedCooldownConsumableConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.SharedCooldownConsumableConfigReader.initSharedCooldownConsumableSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SharedCooldownConsumableConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.SharedCooldownConsumableConfigReader.readSharedCooldownConsumableConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SharedCooldownConsumableConfigReader"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.SkillProcessorArgs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_isZeroLevelActive", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isBoostedSkill", 
    "isBoosterApplicable", 
    "isFire", 
    "isSkillActive", 
    "level", 
    "levelIncrease", 
    "skillConfig", 
    "skillsEfficiency", 
    "tankmenSkillConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Platform and System Integration

### items.artefacts.SkillProcessorArgs._isZeroLevelActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SkillProcessorArgs"
}

**Additional Topics:** Crew and Skills, Platform and System Integration

### items.artefacts.SkillProcessorArgs.isBoosterApplicable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SkillProcessorArgs"
}

**Additional Topics:** Crew and Skills, Platform and System Integration

### items.artefacts.SkillProcessorArgs.isSkillActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SkillProcessorArgs"
}

**Additional Topics:** Crew and Skills, Platform and System Integration

### items.artefacts.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.SmokeConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SMOKE_SLOTS", 
    "_readAttrFactorMods", 
    "_readPostEffectTeams", 
    "initSmokeSlots", 
    "readSmokeConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.SmokeConfigReader._readAttrFactorMods

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.SmokeConfigReader._readPostEffectTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.SmokeConfigReader.initSmokeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.SmokeConfigReader.readSmokeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

**Additional Topics:** Visual Effects, Resources and Configuration

### items.artefacts.SoftException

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

**Additional Topics:** Logging and Diagnostics

### items.artefacts.StaticOptionalDevice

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

### items.artefacts.StaticOptionalDevice._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice._readFactorsFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.defineAttrsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, modulePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.factorsContainCrewLevelIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.getFactorValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.updateVehicleDescrAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

**Additional Topics:** Vehicles

### items.artefacts.Stimulator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "crewLevelIncrease"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Stimulator._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Stimulator"
}

**Additional Topics:** Resources and Configuration

### items.artefacts.SupplySlotFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defineActiveValuesLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.SupplySlotFilter.defineActiveValuesLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotCategories, supplyCategories)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.SupplySlotFilter"
}

### items.artefacts.Tuple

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

### items.artefacts.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Tuple"
}

### items.artefacts.UpgradableExtraHealthReserve

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ExtraHealthReserve", 
    "items.artefacts.UpgradableItem"
  ]
}

**Additional Topics:** Damage and Destruction

### items.artefacts.UpgradableLowNoiseTracks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.LowNoiseTracks", 
    "items.artefacts.UpgradableItem"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.artefacts.UpgradableStaticDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.StaticOptionalDevice", 
    "items.artefacts.UpgradableItem"
  ]
}

### items.artefacts.UpgradeInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UpgradeInfo(upgradedCompDescr,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "upgradedCompDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.artefacts.UpgradeInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradeInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UpgradeInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradeInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UpgradeInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradeInfo.upgradedCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "downgradeInfo", 
    "level"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### items.artefacts.UpgradedItem.downgradeInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradedItem"
}

### items.artefacts.UpgradedItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradedItem"
}

### items.artefacts.UpgradedLowNoiseTracks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.LowNoiseTracks", 
    "items.artefacts.UpgradedItem"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.artefacts.Vector3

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

### items.artefacts.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

**Additional Topics:** Store and Purchases

### items.artefacts.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

**Additional Topics:** Controls and Input

### items.artefacts.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

**Additional Topics:** Controls and Input

### items.artefacts.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.VehicleDescriptor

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

### items.artefacts.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Visual Effects, Python API and Object Model, Vehicle Physics and Movement

### items.artefacts.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.artefacts.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Client-Server Communication, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.artefacts.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, Python API and Object Model

### items.artefacts.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.artefacts.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.artefacts.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.artefacts.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Detection and Visibility, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.artefacts.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.artefacts.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.artefacts.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.artefacts.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.artefacts.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.artefacts.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.artefacts.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.artefacts.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.artefacts.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, Python API and Object Model

### items.artefacts.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Customization, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, XML and Game Configuration

### items.artefacts.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.artefacts._APPLICATION_POSITION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

applicationPosition

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### items.artefacts._readPriceForOperation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, opType, opKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### items.artefacts.findall

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts.readKpi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items.artefacts.Extinguisher - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Extinguisher - **DECLARES_METHOD** -> items.artefacts.Extinguisher.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Extinguisher - **DECLARES_METHOD** -> items.artefacts.Extinguisher._readConfig (Runtime class dictionary)
- items.artefacts.PassiveEngineering - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.PassiveEngineering - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.PassiveEngineering - **DECLARES_METHOD** -> items.artefacts.PassiveEngineering._readConfig (Runtime class dictionary)
- items.artefacts.EpicRecon - **INHERITS** -> items.artefacts.ConsumableRecon (Runtime class __bases__)
- items.artefacts.FrontLineMinefield - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.FrontLineMinefield - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield - **INHERITS** -> items.artefacts.CooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield - **DECLARES_METHOD** -> items.artefacts.FrontLineMinefield._readConfig (Runtime class dictionary)
- items.artefacts.UpgradableLowNoiseTracks - **INHERITS** -> items.artefacts.LowNoiseTracks (Runtime class __bases__)
- items.artefacts.UpgradableLowNoiseTracks - **INHERITS** -> items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.OptionalDevice - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice._readTier (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.isDeluxe (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice._readSpecFactorsFromConfig (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.tier (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.isRegular (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.isTrophy (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice._defineFactorFor (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.isUpgraded (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice.defineActiveLevel (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice.defineActiveValueForSpecFactor (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice._readBasicConfig (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.groupName (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.tierlessName (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice._readCategories (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.isModernized (Runtime property descriptor)
- items.artefacts.OptionalDevice - **DECLARES_METHOD** -> items.artefacts.OptionalDevice.extraName (Runtime class dictionary)
- items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> items.artefacts.OptionalDevice.isUpgradable (Runtime property descriptor)
- items.artefacts.PedantBattleBooster - **INHERITS** -> items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.PedantBattleBooster - **DECLARES_METHOD** -> items.artefacts.PedantBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.PedantBattleBooster - **DECLARES_METHOD** -> items.artefacts.PedantBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.PointVisualScriptEquipment - **INHERITS** -> items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PointVisualScriptEquipment - **DECLARES_METHOD** -> items.artefacts.PointVisualScriptEquipment.isActivationConfirmed (Runtime class dictionary)
- items.artefacts - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.artefacts.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installTurret (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasBurst (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getShot (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.maxHealth (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installComponent (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.modifications (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.objectSlots (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getCost (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installModifications (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.role (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.hasTag (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.prerequisites (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.getDevices (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- items.artefacts.VehicleDescriptor - **DECLARES_METHOD** -> items.artefacts.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor - **DECLARES_PROPERTY** -> items.artefacts.VehicleDescriptor.hasCharge (Runtime property descriptor)
- items.artefacts.LastEffortBattleBooster - **INHERITS** -> items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.LastEffortBattleBooster - **DECLARES_METHOD** -> items.artefacts.LastEffortBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.LastEffortBattleBooster - **DECLARES_METHOD** -> items.artefacts.LastEffortBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.BasicItem - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.artefacts.BasicItem - **DECLARES_PROPERTY** -> items.artefacts.BasicItem.itemTypeName (Runtime property descriptor)
- items.artefacts.BasicItem - **DECLARES_PROPERTY** -> items.artefacts.BasicItem.description (Runtime property descriptor)
- items.artefacts.BasicItem - **DECLARES_PROPERTY** -> items.artefacts.BasicItem.shortUserString (Runtime property descriptor)
- items.artefacts.BasicItem - **DECLARES_METHOD** -> items.artefacts.BasicItem._getDescription (Runtime class dictionary)
- items.artefacts.BasicItem - **DECLARES_PROPERTY** -> items.artefacts.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.artefacts.BasicItem - **DECLARES_PROPERTY** -> items.artefacts.BasicItem.userString (Runtime property descriptor)
- items.artefacts.BasicItem - **DECLARES_PROPERTY** -> items.artefacts.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.artefacts.BasicItem - **DECLARES_METHOD** -> items.artefacts.BasicItem.copy (Runtime class dictionary)
- items.artefacts.AreaMarkerConfigReader - **INHERITS** -> items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- items.artefacts.AreaMarkerConfigReader - **DECLARES_METHOD** -> items.artefacts.AreaMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- items.artefacts.AreaMarkerConfigReader - **DECLARES_METHOD** -> items.artefacts.AreaMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- items.artefacts.InspireConfigReader - **INHERITS** -> items.artefacts.BuffConfigReader (Runtime class __bases__)
- items.artefacts.InspireConfigReader - **DECLARES_METHOD** -> items.artefacts.InspireConfigReader.readInspireConfig (Runtime class dictionary)
- items.artefacts.InspireConfigReader - **DECLARES_METHOD** -> items.artefacts.InspireConfigReader.initInspireSlots (Runtime class dictionary)
- items.artefacts.Repairkit - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Repairkit - **DECLARES_METHOD** -> items.artefacts.Repairkit._readConfig (Runtime class dictionary)
- items.artefacts.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.artefacts.Tuple - **DECLARES_METHOD** -> items.artefacts.Tuple._gorg (Runtime class dictionary)
- items.artefacts.UpgradableExtraHealthReserve - **INHERITS** -> items.artefacts.ExtraHealthReserve (Runtime class __bases__)
- items.artefacts.UpgradableExtraHealthReserve - **INHERITS** -> items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.Enum - **DECLARES_METHOD** -> items.artefacts.Enum._member_type_ (Runtime class dictionary)
- items.artefacts.Enum - **DECLARES_METHOD** -> items.artefacts.Enum._convert (Runtime class dictionary)
- items.artefacts.UpgradedLowNoiseTracks - **INHERITS** -> items.artefacts.LowNoiseTracks (Runtime class __bases__)
- items.artefacts.UpgradedLowNoiseTracks - **INHERITS** -> items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.AdditiveBattleBooster - **INHERITS** -> items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.artefacts.AdditiveBattleBooster - **DECLARES_METHOD** -> items.artefacts.AdditiveBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.AdditiveBattleBooster - **DECLARES_METHOD** -> items.artefacts.AdditiveBattleBooster._readLevelConfig (Runtime class dictionary)
- items.artefacts.AoeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.artefacts.PassiveConsumable - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.PassiveConsumable - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.PassiveConsumable - **DECLARES_METHOD** -> items.artefacts.PassiveConsumable._readConfig (Runtime class dictionary)
- items.artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.EffectsConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.MarkersConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment - **DECLARES_METHOD** -> items.artefacts.AreaOfEffectEquipment._readActionConfig (Runtime class dictionary)
- items.artefacts.AreaOfEffectEquipment - **DECLARES_METHOD** -> items.artefacts.AreaOfEffectEquipment._readConfig (Runtime class dictionary)
- items.artefacts.CGFEquipmentItem - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.CGFEquipmentItem - **DECLARES_METHOD** -> items.artefacts.CGFEquipmentItem._readConfig (Runtime class dictionary)
- items.artefacts.FLAvatarStealthRadar - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar - **INHERITS** -> items.artefacts.CooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar - **INHERITS** -> items.artefacts.InspireConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar - **DECLARES_METHOD** -> items.artefacts.FLAvatarStealthRadar.readOverFactorsFromConfig (Runtime class dictionary)
- items.artefacts.FLAvatarStealthRadar - **DECLARES_METHOD** -> items.artefacts.FLAvatarStealthRadar._readConfig (Runtime class dictionary)
- items.artefacts.DOTParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.DOTParams - **DECLARES_METHOD** -> items.artefacts.DOTParams._readConfig (Runtime class dictionary)
- items.artefacts.SupplySlotFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.SupplySlotFilter - **DECLARES_METHOD** -> items.artefacts.SupplySlotFilter.defineActiveValuesLevel (Runtime class dictionary)
- items.artefacts.EpicInspire - **INHERITS** -> items.artefacts.ConsumableInspire (Runtime class __bases__)
- items.artefacts.EpicInspire - **DECLARES_METHOD** -> items.artefacts.EpicInspire._readConfig (Runtime class dictionary)
- items.artefacts.RemovedRpmLimiter - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.RemovedRpmLimiter - **DECLARES_METHOD** -> items.artefacts.RemovedRpmLimiter.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.RemovedRpmLimiter - **DECLARES_METHOD** -> items.artefacts.RemovedRpmLimiter._readConfig (Runtime class dictionary)
- items.artefacts.Afterburning - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Afterburning - **DECLARES_METHOD** -> items.artefacts.Afterburning.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Afterburning - **DECLARES_METHOD** -> items.artefacts.Afterburning._readConfig (Runtime class dictionary)
- items.artefacts.SkillProcessorArgs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.SkillProcessorArgs - **DECLARES_METHOD** -> items.artefacts.SkillProcessorArgs.isBoosterApplicable (Runtime class dictionary)
- items.artefacts.SkillProcessorArgs - **DECLARES_METHOD** -> items.artefacts.SkillProcessorArgs._isZeroLevelActive (Runtime class dictionary)
- items.artefacts.SkillProcessorArgs - **DECLARES_METHOD** -> items.artefacts.SkillProcessorArgs.isSkillActive (Runtime class dictionary)
- items.artefacts.Artefact - **INHERITS** -> items.basic_item.BasicItem (Runtime class __bases__)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.weightOnVehicle (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.checkCompatibilityWithActiveOther (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.checkCompatibilityWithVehicle (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.compatibleNations (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.getVehicleFilter (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.checkCompatibilityWithOther (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.removeItem (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.updatePrice (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_PROPERTY** -> items.artefacts.Artefact.archetype (Runtime property descriptor)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact._readConfig (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact._readWeight (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_PROPERTY** -> items.artefacts.Artefact.tooltipParams (Runtime property descriptor)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact._readExportParams (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact._readBasicConfig (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_PROPERTY** -> items.artefacts.Artefact.groupName (Runtime property descriptor)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.init (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_PROPERTY** -> items.artefacts.Artefact.tooltipSection (Runtime property descriptor)
- items.artefacts.Artefact - **DECLARES_PROPERTY** -> items.artefacts.Artefact.isAvatarEquipment (Runtime property descriptor)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.checkCompatibilityWithComponents (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact.extraName (Runtime class dictionary)
- items.artefacts.Artefact - **DECLARES_METHOD** -> items.artefacts.Artefact._getExportParamsDict (Runtime class dictionary)
- items.artefacts.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.LevelBasedVisualScriptEquipment - **INHERITS** -> items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- items.artefacts.LevelBasedVisualScriptEquipment - **DECLARES_METHOD** -> items.artefacts.LevelBasedVisualScriptEquipment._readConfig (Runtime class dictionary)
- items.artefacts.LevelBasedVisualScriptEquipment - **DECLARES_METHOD** -> items.artefacts.LevelBasedVisualScriptEquipment.getRadiusBasedOnSkillLevel (Runtime class dictionary)
- items.artefacts.CamouflageNet - **INHERITS** -> items.artefacts.StillVehicleOptionalDevice (Runtime class __bases__)
- items.artefacts.CamouflageNet - **DECLARES_METHOD** -> items.artefacts.CamouflageNet.updateFactorsDictWithTransformed (Runtime class dictionary)
- items.artefacts.CamouflageNet - **DECLARES_METHOD** -> items.artefacts.CamouflageNet._checkAspect (Runtime class dictionary)
- items.artefacts.CamouflageNet - **DECLARES_PROPERTY** -> items.artefacts.CamouflageNet.competesBy (Runtime property descriptor)
- items.artefacts.CamouflageNet - **DECLARES_METHOD** -> items.artefacts.CamouflageNet.transformFactors (Runtime class dictionary)
- items.artefacts.CamouflageNet - **DECLARES_METHOD** -> items.artefacts.CamouflageNet.extraName (Runtime class dictionary)
- items.artefacts.UpgradedItem - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.UpgradedItem - **DECLARES_PROPERTY** -> items.artefacts.UpgradedItem.downgradeInfo (Runtime property descriptor)
- items.artefacts.UpgradedItem - **DECLARES_PROPERTY** -> items.artefacts.UpgradedItem.level (Runtime property descriptor)
- items.artefacts.EffectsConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.EffectsConfigReader - **DECLARES_METHOD** -> items.artefacts.EffectsConfigReader.initEffectsInformation (Runtime class dictionary)
- items.artefacts.EffectsConfigReader - **DECLARES_METHOD** -> items.artefacts.EffectsConfigReader.readEffectConfig (Runtime class dictionary)
- items.artefacts.EffectsConfigReader - **DECLARES_METHOD** -> items.artefacts.EffectsConfigReader._readSequencesConfig (Runtime class dictionary)
- items.artefacts.EffectsConfigReader - **DECLARES_METHOD** -> items.artefacts.EffectsConfigReader._readEffect (Runtime class dictionary)
- items.artefacts.ReconConfigReader - **INHERITS** -> items.artefacts.PlaneConfigReader (Runtime class __bases__)
- items.artefacts.ReconConfigReader - **DECLARES_METHOD** -> items.artefacts.ReconConfigReader._ReconConfigReader__readEntitiesToSearch (Runtime class dictionary)
- items.artefacts.ReconConfigReader - **DECLARES_METHOD** -> items.artefacts.ReconConfigReader.initReconSlots (Runtime class dictionary)
- items.artefacts.ReconConfigReader - **DECLARES_METHOD** -> items.artefacts.ReconConfigReader.readReconConfig (Runtime class dictionary)
- items.artefacts - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.artefacts.FortConsumableInspire - **INHERITS** -> items.artefacts.ConsumableInspire (Runtime class __bases__)
- items.artefacts - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- items.artefacts.FLRegenerationKit - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.FLRegenerationKit - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FLRegenerationKit - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.FLRegenerationKit - **DECLARES_METHOD** -> items.artefacts.FLRegenerationKit._readConfig (Runtime class dictionary)
- items.artefacts.CommonXmlSectionReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.CommonXmlSectionReader - **DECLARES_METHOD** -> items.artefacts.CommonXmlSectionReader._CommonXmlSectionReader__createReaders (Runtime class dictionary)
- items.artefacts.CommonXmlSectionReader - **DECLARES_METHOD** -> items.artefacts.CommonXmlSectionReader.read (Runtime class dictionary)
- items.artefacts.SmokeConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.SmokeConfigReader - **DECLARES_METHOD** -> items.artefacts.SmokeConfigReader.initSmokeSlots (Runtime class dictionary)
- items.artefacts.SmokeConfigReader - **DECLARES_METHOD** -> items.artefacts.SmokeConfigReader._readAttrFactorMods (Runtime class dictionary)
- items.artefacts.SmokeConfigReader - **DECLARES_METHOD** -> items.artefacts.SmokeConfigReader._readPostEffectTeams (Runtime class dictionary)
- items.artefacts.SmokeConfigReader - **DECLARES_METHOD** -> items.artefacts.SmokeConfigReader.readSmokeConfig (Runtime class dictionary)
- items.artefacts.EpicArtillery - **INHERITS** -> items.artefacts.ConsumableArtillery (Runtime class __bases__)
- items.artefacts.UpgradeInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.artefacts.UpgradeInfo - **DECLARES_METHOD** -> items.artefacts.UpgradeInfo._make (Runtime class dictionary)
- items.artefacts.UpgradeInfo - **DECLARES_PROPERTY** -> items.artefacts.UpgradeInfo.upgradedCompDescr (Runtime property descriptor)
- items.artefacts.UpgradeInfo - **DECLARES_METHOD** -> items.artefacts.UpgradeInfo._replace (Runtime class dictionary)
- items.artefacts.UpgradeInfo - **DECLARES_METHOD** -> items.artefacts.UpgradeInfo._asdict (Runtime class dictionary)
- items.artefacts.Stimulator - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Stimulator - **DECLARES_METHOD** -> items.artefacts.Stimulator._readConfig (Runtime class dictionary)
- items.artefacts.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- items.artefacts.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- items.artefacts.Set - **DECLARES_METHOD** -> items.artefacts.Set._gorg (Runtime class dictionary)
- items.artefacts.InvisibilityBattleBooster - **INHERITS** -> items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.artefacts.InvisibilityBattleBooster - **DECLARES_METHOD** -> items.artefacts.InvisibilityBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.InvisibilityBattleBooster - **DECLARES_METHOD** -> items.artefacts.InvisibilityBattleBooster._readLevelConfig (Runtime class dictionary)
- items.artefacts.FactorBattleBooster - **INHERITS** -> items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.artefacts.FactorBattleBooster - **DECLARES_METHOD** -> items.artefacts.FactorBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.FactorBattleBooster - **DECLARES_METHOD** -> items.artefacts.FactorBattleBooster._readLevelConfig (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice - **INHERITS** -> items.artefacts.OptionalDevice (Runtime class __bases__)
- items.artefacts.StaticOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StaticOptionalDevice.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StaticOptionalDevice.getFactorValue (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StaticOptionalDevice.defineAttrsDict (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StaticOptionalDevice._readConfig (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StaticOptionalDevice.factorsContainCrewLevelIncrease (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StaticOptionalDevice._readFactorsFromConfig (Runtime class dictionary)
- items.artefacts.Grousers - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.Grousers - **DECLARES_METHOD** -> items.artefacts.Grousers.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.Grousers - **DECLARES_METHOD** -> items.artefacts.Grousers._readConfig (Runtime class dictionary)
- items.artefacts.OPT_DEV_TYPE_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.OPT_DEV_TYPE_TAG - **DECLARES_METHOD** -> items.artefacts.OPT_DEV_TYPE_TAG.checkTags (Runtime class dictionary)
- items.artefacts.EpicBomber - **INHERITS** -> items.artefacts.ConsumableBomber (Runtime class __bases__)
- items.artefacts.AttrsOperation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.AttrsOperation - **DECLARES_METHOD** -> items.artefacts.AttrsOperation.updateDictWithAttribute (Runtime class dictionary)
- items.artefacts - **IMPORTS** -> nations (Runtime module namespace reference)
- items.artefacts.CountableConsumableConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.CountableConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.CountableConsumableConfigReader.readCountableConsumableConfig (Runtime class dictionary)
- items.artefacts.CountableConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.CountableConsumableConfigReader.initCountableConsumableSlots (Runtime class dictionary)
- items.artefacts.EpicSmoke - **INHERITS** -> items.artefacts.ConsumableSmoke (Runtime class __bases__)
- items.artefacts.BuffConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.BuffConfigReader - **DECLARES_METHOD** -> items.artefacts.BuffConfigReader.initBuffSlots (Runtime class dictionary)
- items.artefacts.BuffConfigReader - **DECLARES_METHOD** -> items.artefacts.BuffConfigReader.readBuffConfig (Runtime class dictionary)
- items.artefacts.FLPassiveEngineering - **INHERITS** -> items.artefacts.PassiveEngineering (Runtime class __bases__)
- items.artefacts.DynamicEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForLevel (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment.configContainCrewLevelIncrease (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment.getLevelIDForVehicle (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment.doesDependOnOptionalDevice (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment.getLevelParamsForDevice (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment._readConfig (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.DynamicEquipment - **DECLARES_METHOD** -> items.artefacts.DynamicEquipment._readLevelConfig (Runtime class dictionary)
- items.artefacts.Marker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.Marker - **DECLARES_METHOD** -> items.artefacts.Marker._validate (Runtime class dictionary)
- items.artefacts.Marker - **DECLARES_METHOD** -> items.artefacts.Marker.readConfig (Runtime class dictionary)
- items.artefacts.RageEquipmentConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.RageEquipmentConfigReader - **DECLARES_METHOD** -> items.artefacts.RageEquipmentConfigReader.initRageEquipmentSlots (Runtime class dictionary)
- items.artefacts.RageEquipmentConfigReader - **DECLARES_METHOD** -> items.artefacts.RageEquipmentConfigReader.readRageEquipmentConfig (Runtime class dictionary)
- items.artefacts.Bomber - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Bomber - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.Bomber - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- items.artefacts.Bomber - **INHERITS** -> items.artefacts.BomberConfigReader (Runtime class __bases__)
- items.artefacts.Bomber - **DECLARES_METHOD** -> items.artefacts.Bomber._readConfig (Runtime class dictionary)
- items.artefacts.SharedCooldownConsumableConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.SharedCooldownConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.SharedCooldownConsumableConfigReader._readCooldownFactors (Runtime class dictionary)
- items.artefacts.SharedCooldownConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.SharedCooldownConsumableConfigReader.initSharedCooldownConsumableSlots (Runtime class dictionary)
- items.artefacts.SharedCooldownConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.SharedCooldownConsumableConfigReader.readSharedCooldownConsumableConfig (Runtime class dictionary)
- items.artefacts.Minefield - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Minefield - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.Minefield - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.Minefield - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- items.artefacts.Minefield - **DECLARES_METHOD** -> items.artefacts.Minefield._readConfig (Runtime class dictionary)
- items.artefacts.AttackArtilleryFortEquipment - **INHERITS** -> items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- items.artefacts.AttackArtilleryFortEquipment - **DECLARES_METHOD** -> items.artefacts.AttackArtilleryFortEquipment._AttackArtilleryFortEquipment__readDamageVehicleAction (Runtime class dictionary)
- items.artefacts.AttackArtilleryFortEquipment - **DECLARES_METHOD** -> items.artefacts.AttackArtilleryFortEquipment._readConfig (Runtime class dictionary)
- items.artefacts.HOTParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.HOTParams - **DECLARES_METHOD** -> items.artefacts.HOTParams._readConfig (Runtime class dictionary)
- items.artefacts.MineParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.MineParams - **DECLARES_METHOD** -> items.artefacts.MineParams._readConfig (Runtime class dictionary)
- items.artefacts.BaseMarkerConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.BaseMarkerConfigReader - **DECLARES_METHOD** -> items.artefacts.BaseMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- items.artefacts.BaseMarkerConfigReader - **DECLARES_METHOD** -> items.artefacts.BaseMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- items.artefacts.PoiRadarEquipment - **INHERITS** -> items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PoiRadarEquipment - **DECLARES_METHOD** -> items.artefacts.PoiRadarEquipment._readConfig (Runtime class dictionary)
- items.artefacts.UpgradableStaticDevice - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.UpgradableStaticDevice - **INHERITS** -> items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.set (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.flatDistTo (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.distTo (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.pitch (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.distSqrTo (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.cross2D (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.scale (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.angle (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.setVector (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.yaw (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.getVector (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.isZero (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.lengthSquared (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.tuple (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.normalise (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.setPitchYaw (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.isReference (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.z (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.list (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.signedAngle (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.length (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.y (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_PROPERTY** -> items.artefacts.Vector3.x (Runtime property descriptor)
- items.artefacts.Vector3 - **DECLARES_METHOD** -> items.artefacts.Vector3.dot (Runtime class dictionary)
- items.artefacts.Markers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.Markers - **DECLARES_METHOD** -> items.artefacts.Markers.readConfig (Runtime class dictionary)
- items.artefacts.UpgradableImprovedConfiguration - **INHERITS** -> items.artefacts.ImprovedConfiguration (Runtime class __bases__)
- items.artefacts.UpgradableImprovedConfiguration - **INHERITS** -> items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.Equipment - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment._readBasicConfig (Runtime class dictionary)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment.extraName (Runtime class dictionary)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment.offload (Runtime class dictionary)
- items.artefacts.Equipment - **DECLARES_METHOD** -> items.artefacts.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- items.artefacts.DowngradeInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.artefacts.DowngradeInfo - **DECLARES_METHOD** -> items.artefacts.DowngradeInfo._make (Runtime class dictionary)
- items.artefacts.DowngradeInfo - **DECLARES_METHOD** -> items.artefacts.DowngradeInfo._replace (Runtime class dictionary)
- items.artefacts.DowngradeInfo - **DECLARES_METHOD** -> items.artefacts.DowngradeInfo._asdict (Runtime class dictionary)
- items.artefacts.DowngradeInfo - **DECLARES_PROPERTY** -> items.artefacts.DowngradeInfo.downgradedCompDescr (Runtime property descriptor)
- items.artefacts.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.artefacts.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.artefacts.Dict - **DECLARES_METHOD** -> items.artefacts.Dict._gorg (Runtime class dictionary)
- items.artefacts.Circle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.Circle - **DECLARES_METHOD** -> items.artefacts.Circle.readConfig (Runtime class dictionary)
- items.artefacts.CooldownConsumableConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.CooldownConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.CooldownConsumableConfigReader.readConsumableWithTimeConfig (Runtime class dictionary)
- items.artefacts.CooldownConsumableConfigReader - **DECLARES_METHOD** -> items.artefacts.CooldownConsumableConfigReader.initConsumableWithDeployTimeSlots (Runtime class dictionary)
- items.artefacts.Fuel - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Fuel - **DECLARES_METHOD** -> items.artefacts.Fuel.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Fuel - **DECLARES_METHOD** -> items.artefacts.Fuel._readConfig (Runtime class dictionary)
- items.artefacts._ArtefactFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts._ArtefactFilter - **DECLARES_METHOD** -> items.artefacts._ArtefactFilter.inActive (Runtime class dictionary)
- items.artefacts._ArtefactFilter - **DECLARES_METHOD** -> items.artefacts._ArtefactFilter.inInstalled (Runtime class dictionary)
- items.artefacts.RotationMechanisms - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.RotationMechanisms - **DECLARES_METHOD** -> items.artefacts.RotationMechanisms.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.RotationMechanisms - **DECLARES_METHOD** -> items.artefacts.RotationMechanisms._readConfig (Runtime class dictionary)
- items.artefacts.ArcadeEquipmentConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> items.artefacts.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- items.artefacts.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> items.artefacts.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- items.artefacts.VehicleFactorsXmlReader - **INHERITS** -> items.artefacts.CommonXmlSectionReader (Runtime class __bases__)
- items.artefacts.VehicleFactorsXmlReader - **DECLARES_METHOD** -> items.artefacts.VehicleFactorsXmlReader.readFactors (Runtime class dictionary)
- items.artefacts.HealPointConfigReader - **INHERITS** -> items.artefacts.BuffConfigReader (Runtime class __bases__)
- items.artefacts.HealPointConfigReader - **DECLARES_METHOD** -> items.artefacts.HealPointConfigReader.readHealPointConfig (Runtime class dictionary)
- items.artefacts.HealPointConfigReader - **DECLARES_METHOD** -> items.artefacts.HealPointConfigReader.initHealPointSlots (Runtime class dictionary)
- items.artefacts.Stereoscope - **INHERITS** -> items.artefacts.StillVehicleOptionalDevice (Runtime class __bases__)
- items.artefacts.Stereoscope - **DECLARES_METHOD** -> items.artefacts.Stereoscope.updateFactorsDictWithTransformed (Runtime class dictionary)
- items.artefacts.Stereoscope - **DECLARES_METHOD** -> items.artefacts.Stereoscope._checkAspect (Runtime class dictionary)
- items.artefacts.Stereoscope - **DECLARES_METHOD** -> items.artefacts.Stereoscope.transformFactors (Runtime class dictionary)
- items.artefacts.Stereoscope - **DECLARES_METHOD** -> items.artefacts.Stereoscope._readConfig (Runtime class dictionary)
- items.artefacts.Stereoscope - **DECLARES_METHOD** -> items.artefacts.Stereoscope.extraName (Runtime class dictionary)
- items.artefacts.ArtilleryConfigReader - **INHERITS** -> items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- items.artefacts.ArtilleryConfigReader - **DECLARES_METHOD** -> items.artefacts.ArtilleryConfigReader.readArtilleryConfig (Runtime class dictionary)
- items.artefacts.ArtilleryConfigReader - **DECLARES_METHOD** -> items.artefacts.ArtilleryConfigReader.initArtillerySlots (Runtime class dictionary)
- items.artefacts.ConsumableInspire - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableInspire - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableInspire - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableInspire - **INHERITS** -> items.artefacts.InspireConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableInspire - **DECLARES_METHOD** -> items.artefacts.ConsumableInspire._readConfig (Runtime class dictionary)
- items.artefacts.PoiArtilleryEquipment - **INHERITS** -> items.artefacts.PointVisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PoiArtilleryEquipment - **INHERITS** -> items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- items.artefacts.PoiArtilleryEquipment - **INHERITS** -> items.artefacts.EffectsConfigReader (Runtime class __bases__)
- items.artefacts.PoiArtilleryEquipment - **DECLARES_METHOD** -> items.artefacts.PoiArtilleryEquipment._readConfig (Runtime class dictionary)
- items.artefacts.PoiIlluminationFlareEquipment - **INHERITS** -> items.artefacts.PointVisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PoiIlluminationFlareEquipment - **INHERITS** -> items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- items.artefacts.PoiIlluminationFlareEquipment - **DECLARES_METHOD** -> items.artefacts.PoiIlluminationFlareEquipment.initMarkerInformation (Runtime class dictionary)
- items.artefacts.PoiIlluminationFlareEquipment - **DECLARES_METHOD** -> items.artefacts.PoiIlluminationFlareEquipment._readConfig (Runtime class dictionary)
- items.artefacts.VehicleFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter._getSubFiltersForVehType (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter._readVehicleFilterInfo (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter.getLevelRange (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter.compatibleNations (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter._getSubFilters (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter._checkCompatibility (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter.checkCompatibilityWithVehType (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter.checkCompatibility (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter.readVehicleFilter (Runtime class dictionary)
- items.artefacts.VehicleFilter - **DECLARES_METHOD** -> items.artefacts.VehicleFilter.checkCompatibilityWithComponents (Runtime class dictionary)
- items.artefacts.LevelsFactor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.LevelsFactor - **DECLARES_METHOD** -> items.artefacts.LevelsFactor.applyLevelToAttrsDict (Runtime class dictionary)
- items.artefacts.LevelsFactor - **DECLARES_METHOD** -> items.artefacts.LevelsFactor.readTypelessLevelsFactor (Runtime class dictionary)
- items.artefacts.LevelsFactor - **DECLARES_METHOD** -> items.artefacts.LevelsFactor.getActiveValue (Runtime class dictionary)
- items.artefacts.LevelsFactor - **DECLARES_METHOD** -> items.artefacts.LevelsFactor.readLevelsFactor (Runtime class dictionary)
- items.artefacts.LevelsFactor - **DECLARES_METHOD** -> items.artefacts.LevelsFactor._readFactorValues (Runtime class dictionary)
- items.artefacts.DataSection - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asMatrix (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asBlob (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeVector2s (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeString (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.copyToZip (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeWideStrings (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readVector3 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeInt64 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.childName (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.getFirstIndex (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.has_key (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readWideString (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asString (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readMatrix (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.write (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asVector4 (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asFloat (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readVector4s (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readFloat (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readInt64 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeMatrix (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.cleanName (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeBool (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readInt (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readWideStrings (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeVector3 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asVector2 (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readBlob (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeFloats (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeVector4 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readBool (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readFloats (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.createSection (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readStrings (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asVector3 (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.parentSection (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asWideString (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeVector3s (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.name (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.keys (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readVector4 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readVector2 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.isAttribute (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeStrings (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readInts (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.insertSection (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.createSectionFromString (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.copy (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readString (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asBinary (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.child (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.save (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asBool (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asInt64 (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.deleteSection (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.items (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.isNameClean (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeWideString (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.rootSection (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeBlob (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeVector2 (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.values (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeFloat (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeInt (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.references (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readVector3s (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.writeInts (Runtime class dictionary)
- items.artefacts.DataSection - **DECLARES_PROPERTY** -> items.artefacts.DataSection.asInt (Runtime property descriptor)
- items.artefacts.DataSection - **DECLARES_METHOD** -> items.artefacts.DataSection.readVector2s (Runtime class dictionary)
- items.artefacts.AttackBomberEquipment - **INHERITS** -> items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- items.artefacts.ConsumableRecon - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableRecon - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableRecon - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableRecon - **INHERITS** -> items.artefacts.ReconConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableRecon - **DECLARES_METHOD** -> items.artefacts.ConsumableRecon._readConfig (Runtime class dictionary)
- items.artefacts.VisualScriptEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.VisualScriptEquipment - **DECLARES_METHOD** -> items.artefacts.VisualScriptEquipment.isActivationConfirmed (Runtime class dictionary)
- items.artefacts.VisualScriptEquipment - **DECLARES_METHOD** -> items.artefacts.VisualScriptEquipment._exportSlotsToVSE (Runtime class dictionary)
- items.artefacts.VisualScriptEquipment - **DECLARES_METHOD** -> items.artefacts.VisualScriptEquipment._readConfig (Runtime class dictionary)
- items.artefacts - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.artefacts.OrderTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- items.artefacts.OrderTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- items.artefacts.OrderTypes - **DECLARES_METHOD** -> items.artefacts.OrderTypes._member_type_ (Runtime class dictionary)
- items.artefacts.OrderTypes - **DECLARES_METHOD** -> items.artefacts.OrderTypes.values (Runtime class dictionary)
- items.artefacts.UpgradableRotationMechanisms - **INHERITS** -> items.artefacts.RotationMechanisms (Runtime class __bases__)
- items.artefacts.UpgradableRotationMechanisms - **INHERITS** -> items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.GroupSkillProcessorArgs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.ConsumableArtillery - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableArtillery - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableArtillery - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableArtillery - **INHERITS** -> items.artefacts.ArtilleryConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableArtillery - **DECLARES_METHOD** -> items.artefacts.ConsumableArtillery._readConfig (Runtime class dictionary)
- items.artefacts.TooltipConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.TooltipConfigReader - **DECLARES_METHOD** -> items.artefacts.TooltipConfigReader.initTooltipInformation (Runtime class dictionary)
- items.artefacts.TooltipConfigReader - **DECLARES_METHOD** -> items.artefacts.TooltipConfigReader.readTooltipInformation (Runtime class dictionary)
- items.artefacts.ArenaAimLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.ArenaAimLimits - **DECLARES_METHOD** -> items.artefacts.ArenaAimLimits.readConfig (Runtime class dictionary)
- items.artefacts.ArenaAimLimits - **DECLARES_METHOD** -> items.artefacts.ArenaAimLimits._readConfig (Runtime class dictionary)
- items.artefacts.UpgradedStaticDevice - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.UpgradedStaticDevice - **INHERITS** -> items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts._OptionalDeviceFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts._OptionalDeviceFilter - **DECLARES_METHOD** -> items.artefacts._OptionalDeviceFilter.checkCompatibilityWithDevice (Runtime class dictionary)
- items.artefacts._OptionalDeviceFilter - **DECLARES_METHOD** -> items.artefacts._OptionalDeviceFilter.checkCompatibility (Runtime class dictionary)
- items.artefacts.SkillEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.SkillEquipment - **DECLARES_METHOD** -> items.artefacts.SkillEquipment.updateCrewSkill (Runtime class dictionary)
- items.artefacts.SkillEquipment - **DECLARES_METHOD** -> items.artefacts.SkillEquipment._readConfig (Runtime class dictionary)
- items.artefacts.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.artefacts.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.artefacts.List - **DECLARES_METHOD** -> items.artefacts.List._gorg (Runtime class dictionary)
- items.artefacts.ExtraHealthReserve - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.ExtraHealthReserve - **DECLARES_METHOD** -> items.artefacts.ExtraHealthReserve.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.SixthSenseBattleBooster - **INHERITS** -> items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.SixthSenseBattleBooster - **DECLARES_METHOD** -> items.artefacts.SixthSenseBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.SixthSenseBattleBooster - **DECLARES_METHOD** -> items.artefacts.SixthSenseBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.FactorSkillBattleBooster - **INHERITS** -> items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.FactorSkillBattleBooster - **DECLARES_METHOD** -> items.artefacts.FactorSkillBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.FactorSkillBattleBooster - **DECLARES_METHOD** -> items.artefacts.FactorSkillBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.RageBomber - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.RageBomber - **INHERITS** -> items.artefacts.RageEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.RageBomber - **INHERITS** -> items.artefacts.BomberConfigReader (Runtime class __bases__)
- items.artefacts.RageBomber - **DECLARES_METHOD** -> items.artefacts.RageBomber._readConfig (Runtime class dictionary)
- items.artefacts.Smoke - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Smoke - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.Smoke - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- items.artefacts.Smoke - **INHERITS** -> items.artefacts.SmokeConfigReader (Runtime class __bases__)
- items.artefacts.Smoke - **DECLARES_METHOD** -> items.artefacts.Smoke._readConfig (Runtime class dictionary)
- items.artefacts.DynComponentsGroupEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.DynComponentsGroupEquipment - **DECLARES_METHOD** -> items.artefacts.DynComponentsGroupEquipment._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableBomber - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableBomber - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableBomber - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableBomber - **INHERITS** -> items.artefacts.BomberConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableBomber - **DECLARES_METHOD** -> items.artefacts.ConsumableBomber._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableSmoke - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableSmoke - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableSmoke - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableSmoke - **INHERITS** -> items.artefacts.SmokeConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableSmoke - **DECLARES_METHOD** -> items.artefacts.ConsumableSmoke._readConfig (Runtime class dictionary)
- items.artefacts.PlaneConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.PlaneConfigReader - **DECLARES_METHOD** -> items.artefacts.PlaneConfigReader.initPlaneSlots (Runtime class dictionary)
- items.artefacts.PlaneConfigReader - **DECLARES_METHOD** -> items.artefacts.PlaneConfigReader.readPlaneConfig (Runtime class dictionary)
- items.artefacts.RageArtillery - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.RageArtillery - **INHERITS** -> items.artefacts.RageEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.RageArtillery - **INHERITS** -> items.artefacts.ArtilleryConfigReader (Runtime class __bases__)
- items.artefacts.RageArtillery - **DECLARES_METHOD** -> items.artefacts.RageArtillery._readConfig (Runtime class dictionary)
- items.artefacts.LowNoiseTracks - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.LowNoiseTracks - **DECLARES_METHOD** -> items.artefacts.LowNoiseTracks.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.ImprovedConfiguration - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.ImprovedConfiguration - **DECLARES_METHOD** -> items.artefacts.ImprovedConfiguration.extraName (Runtime class dictionary)
- items.artefacts.ImprovedConfiguration - **DECLARES_METHOD** -> items.artefacts.ImprovedConfiguration._readConfig (Runtime class dictionary)
- items.artefacts.UpgradedExtraHealthReserve - **INHERITS** -> items.artefacts.ExtraHealthReserve (Runtime class __bases__)
- items.artefacts.UpgradedExtraHealthReserve - **INHERITS** -> items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.TTC_TOOLTIP_SECTIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.ExportParamsTag - **INHERITS** -> enum.Enum (Runtime class __bases__)
- items.artefacts.ExportParamsTag - **DECLARES_METHOD** -> items.artefacts.ExportParamsTag._member_type_ (Runtime class dictionary)
- items.artefacts.UpgradedImprovedConfiguration - **INHERITS** -> items.artefacts.ImprovedConfiguration (Runtime class __bases__)
- items.artefacts.UpgradedImprovedConfiguration - **INHERITS** -> items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.AreaShow - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts - **IMPORTS** -> items (Runtime module namespace reference)
- items.artefacts.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.ATTACK_REASON - **DECLARES_METHOD** -> items.artefacts.ATTACK_REASON.getIndex (Runtime class dictionary)
- items.artefacts.ATTACK_REASON - **DECLARES_METHOD** -> items.artefacts.ATTACK_REASON.getValue (Runtime class dictionary)
- items.artefacts - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.artefacts.UpgradableItem - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.UpgradableItem - **DECLARES_METHOD** -> items.artefacts.UpgradableItem._initUpgradeInfo (Runtime class dictionary)
- items.artefacts.UpgradableItem - **DECLARES_PROPERTY** -> items.artefacts.UpgradableItem.level (Runtime property descriptor)
- items.artefacts.UpgradableItem - **DECLARES_PROPERTY** -> items.artefacts.UpgradableItem.upgradeInfo (Runtime property descriptor)
- items.artefacts.UpgradableItem - **DECLARES_METHOD** -> items.artefacts.UpgradableItem._initDowngradeInfo (Runtime class dictionary)
- items.artefacts.UpgradableItem - **DECLARES_PROPERTY** -> items.artefacts.UpgradableItem.downgradeInfo (Runtime property descriptor)
- items.artefacts.UpgradableItem - **DECLARES_METHOD** -> items.artefacts.UpgradableItem._readConfig (Runtime class dictionary)
- items.artefacts.UpgradableItem - **DECLARES_METHOD** -> items.artefacts.UpgradableItem._readUpgradableConfig (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.StillVehicleOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StillVehicleOptionalDevice.updateFactorsDictWithTransformed (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StillVehicleOptionalDevice._checkAspect (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StillVehicleOptionalDevice.transformFactors (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice - **DECLARES_METHOD** -> items.artefacts.StillVehicleOptionalDevice._readConfig (Runtime class dictionary)
- items.artefacts.BomberConfigReader - **INHERITS** -> items.artefacts.PlaneConfigReader (Runtime class __bases__)
- items.artefacts.BomberConfigReader - **DECLARES_METHOD** -> items.artefacts.BomberConfigReader.initBomberSlots (Runtime class dictionary)
- items.artefacts.BomberConfigReader - **DECLARES_METHOD** -> items.artefacts.BomberConfigReader.readBomberConfig (Runtime class dictionary)
- items.artefacts.MarkersConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts.MarkersConfigReader - **DECLARES_METHOD** -> items.artefacts.MarkersConfigReader.initMarkers (Runtime class dictionary)
- items.artefacts.MarkersConfigReader - **DECLARES_METHOD** -> items.artefacts.MarkersConfigReader.readMarkersConfig (Runtime class dictionary)
- items.artefacts.UpgradedRotationMechanisms - **INHERITS** -> items.artefacts.RotationMechanisms (Runtime class __bases__)
- items.artefacts.UpgradedRotationMechanisms - **INHERITS** -> items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.EpicEmptySlot - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts - **IMPORTS** -> os (Runtime module namespace reference)