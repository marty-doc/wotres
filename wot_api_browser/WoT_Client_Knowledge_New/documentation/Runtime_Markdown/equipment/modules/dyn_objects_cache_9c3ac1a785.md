# dyn_objects_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dyn_objects_cache
- **Objects:** 170
- **Updated:** 2026-12-02 10:58:55

## Objects

### dyn_objects_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/dyn_objects_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattleDynamicObjectsCache", 
    "BigWorld", 
    "CGF", 
    "DynObjectsBase", 
    "IBattleDynamicObjectsCache", 
    "MIN_OVER_TERRAIN_HEIGHT", 
    "MIN_UPDATE_INTERVAL", 
    "ZERO_FLOAT", 
    "_AirDrop", 
    "_BattleRoyaleBotClingDeliveryEffect", 
    "_BattleRoyaleBotDeliveryEffect", 
    "_BattleRoyaleBotDeliveryMarkerArea", 
    "_BattleRoyaleDynObjects", 
    "_BattleRoyaleRepairPointEffect", 
    "_BattleRoyaleTrapPointEffect", 
    "_BerserkerEffects", 
    "_BerserkerHullEffect", 
    "_BerserkerTurretEffect", 
    "_COMMON_FEATURES_CONF_STORAGES", 
    "_CONFIG_PATH", 
    "_CommonForBattleRoyaleAndEpicBattleDynObjects", 
    "_DropPlane", 
    "_EpicBattleDynObjects", 
    "_EpicMinesIdleEffect", 
    "_FeatureDynObjects", 
    "_FireCircleEffects", 
    "_KamikazeActivatedEffect", 
    "_KillCamEffectDynObjects", 
    "_Loot", 
    "_MinesDestroyEffect", 
    "_MinesEffects", 
    "_MinesIdleEffect", 
    "_MinesPlantEffect", 
    "_PointsOfInterestConfig", 
    "_PrefabsReader", 
    "_ScenariosEffect", 
    "_SimpleEffect", 
    "_SpawnPointsConfig", 
    "_StPatrickLootEffect", 
    "_StrongholdDynObjects", 
    "_TeamRelatedEffect", 
    "_TerrainCircleSettings", 
    "_VehicleRespawnEffects", 
    "_VehicleUpgradeEffect", 
    "_addPrecacheCandidate", 
    "_createAirDrop", 
    "_createDropPlane", 
    "_createLoots", 
    "_createScenarioEffect", 
    "_logger", 
    "_parseEffectSubsection", 
    "absolute_import", 
    "collectDynObjCache", 
    "createTerrainCircleSettings", 
    "first", 
    "isRendererPipelineDeferred", 
    "logging", 
    "makeCallbackWeak", 
    "namedtuple", 
    "registerDynObjCache", 
    "resource_helper", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### dyn_objects_cache.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.BattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache"
  ]
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.BattleDynamicObjectsCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### dyn_objects_cache.BattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### dyn_objects_cache.BattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### dyn_objects_cache.BattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.BattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.DynObjectsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache.DynObjectsBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.DynObjectsBase"
}

### dyn_objects_cache.DynObjectsBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Damage and Destruction

### dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects

### dyn_objects_cache.DynObjectsBase.getHealPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache.DynObjectsBase.getInspiringEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache.DynObjectsBase.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.DynObjectsBase"
}

### dyn_objects_cache.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### dyn_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### dyn_objects_cache.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache.MIN_OVER_TERRAIN_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Maps and Environment

### dyn_objects_cache.MIN_UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dyn_objects_cache.ZERO_FLOAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### dyn_objects_cache._AirDrop

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AirDrop(model, dropAnimation)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dropAnimation", 
    "model"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Animation, Battle Modes and Scenarios

### dyn_objects_cache._AirDrop._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._AirDrop"
}

### dyn_objects_cache._AirDrop._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AirDrop object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._AirDrop"
}

### dyn_objects_cache._AirDrop._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AirDrop object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._AirDrop"
}

### dyn_objects_cache._AirDrop.dropAnimation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._AirDrop"
}

**Additional Topics:** Animation

### dyn_objects_cache._AirDrop.model

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._AirDrop"
}

**Additional Topics:** Battle Modes and Scenarios

### dyn_objects_cache._BattleRoyaleBotClingDeliveryEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleBotDeliveryEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleBotDeliveryMarkerArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### dyn_objects_cache._BattleRoyaleDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleRoyaleDynObjects__onResourcesLoaded", 
    "_healPointKey", 
    "clear", 
    "destroy", 
    "getAirDrop", 
    "getBerserkerEffects", 
    "getBotClingDeliveryEffect", 
    "getBotDeliveryEffect", 
    "getBotDeliveryMarker", 
    "getDropPlane", 
    "getKamikazeActivatedEffect", 
    "getLoots", 
    "getMinesEffect", 
    "getRepairPointEffect", 
    "getStPatrickLootEffect", 
    "getTrapPointEffect", 
    "getVehicleRespawnEffect", 
    "getVehicleUpgradeEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
  ]
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects._BattleRoyaleDynObjects__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Resources and Configuration, Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects._healPointKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### dyn_objects_cache._BattleRoyaleDynObjects.getAirDrop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects.getBerserkerEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getBotClingDeliveryEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### dyn_objects_cache._BattleRoyaleDynObjects.getDropPlane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects.getKamikazeActivatedEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getLoots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleDynObjects.getMinesEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getRepairPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getStPatrickLootEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getTrapPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleDynObjects.getVehicleRespawnEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### dyn_objects_cache._BattleRoyaleDynObjects.getVehicleUpgradeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### dyn_objects_cache._BattleRoyaleDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._BattleRoyaleRepairPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BattleRoyaleTrapPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._BerserkerEffects

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BerserkerEffects(turretEffect, hullEffect, transformPath)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hullEffect", 
    "transformPath", 
    "turretEffect"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Visual Effects, File System and Packages, Turrets and Guns

### dyn_objects_cache._BerserkerEffects._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._BerserkerEffects._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BerserkerEffects object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._BerserkerEffects._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BerserkerEffects object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._BerserkerEffects.hullEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._BerserkerEffects.transformPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

**Additional Topics:** Visual Effects, File System and Packages

### dyn_objects_cache._BerserkerEffects.turretEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### dyn_objects_cache._BerserkerHullEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._BerserkerTurretEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

**Additional Topics:** Visual Effects, Turrets and Guns

### dyn_objects_cache._CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_healPointKey", 
    "clear", 
    "destroy", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects._healPointKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getHealPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getInspiringEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._DropPlane

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_DropPlane(model, flyAnimation, sound)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flyAnimation", 
    "model", 
    "sound"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Animation, Sound and Audio, Battle Modes and Scenarios

### dyn_objects_cache._DropPlane._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._DropPlane"
}

### dyn_objects_cache._DropPlane._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _DropPlane object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._DropPlane"
}

### dyn_objects_cache._DropPlane._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _DropPlane object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._DropPlane"
}

### dyn_objects_cache._DropPlane.flyAnimation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._DropPlane"
}

**Additional Topics:** Animation

### dyn_objects_cache._DropPlane.model

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._DropPlane"
}

**Additional Topics:** Battle Modes and Scenarios

### dyn_objects_cache._DropPlane.sound

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._DropPlane"
}

**Additional Topics:** Sound and Audio

### dyn_objects_cache._EpicBattleDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMinesEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
  ]
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._EpicBattleDynObjects.getMinesEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._EpicBattleDynObjects"
}

**Additional Topics:** Battle Logic, Visual Effects

### dyn_objects_cache._EpicBattleDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._EpicBattleDynObjects"
}

**Additional Topics:** Battle Logic

### dyn_objects_cache._EpicMinesIdleEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._FeatureDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ROOT_SECTION_NAME", 
    "_init", 
    "clear", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### dyn_objects_cache._FeatureDynObjects._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._FeatureDynObjects"
}

### dyn_objects_cache._FeatureDynObjects.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._FeatureDynObjects"
}

### dyn_objects_cache._FeatureDynObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._FeatureDynObjects"
}

**Additional Topics:** Damage and Destruction

### dyn_objects_cache._FeatureDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._FeatureDynObjects"
}

### dyn_objects_cache._FireCircleEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._PrefabsReader"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._KamikazeActivatedEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._KillCamEffectDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "_ROOT_SECTION_NAME", 
    "_init"
  ], 
  "bases": [
    "dyn_objects_cache._FeatureDynObjects"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._KillCamEffectDynObjects._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._KillCamEffectDynObjects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._Loot

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Loot(prefab, prefabPickup)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prefab", 
    "prefabPickup"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._Loot._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._Loot._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Loot object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._Loot._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Loot object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._Loot.prefab

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._Loot.prefabPickup

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._MinesDestroyEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects

### dyn_objects_cache._MinesEffects

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_MinesEffects(plantEffect, idleEffect, destroyEffect, placeMinesEffect, blowUpEffectName, activationEffect)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activationEffect", 
    "blowUpEffectName", 
    "destroyEffect", 
    "idleEffect", 
    "placeMinesEffect", 
    "plantEffect"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects

### dyn_objects_cache._MinesEffects._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _MinesEffects object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _MinesEffects object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects.activationEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects.blowUpEffectName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects.destroyEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Damage and Destruction, Visual Effects

### dyn_objects_cache._MinesEffects.idleEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects.placeMinesEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesEffects.plantEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesIdleEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._MinesPlantEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._PointsOfInterestConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "createFromXML", 
    "getPointOfInterestPrefab", 
    "getPrefabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._PointsOfInterestConfig.createFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._PointsOfInterestConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._PointsOfInterestConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._PointsOfInterestConfig.getPrefabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._PointsOfInterestConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._PrefabsReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SECTION_NAME", 
    "prefabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._PrefabsReader.prefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._PrefabsReader"
}

### dyn_objects_cache._ScenariosEffect

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ScenariosEffect(path, rate, offset, scaleRatio)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "offset", 
    "path", 
    "rate", 
    "scaleRatio"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, File System and Packages

### dyn_objects_cache._ScenariosEffect._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._ScenariosEffect._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ScenariosEffect object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._ScenariosEffect._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ScenariosEffect object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._ScenariosEffect.offset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._ScenariosEffect.path

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, File System and Packages

### dyn_objects_cache._ScenariosEffect.rate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._ScenariosEffect.scaleRatio

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._SimpleEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._SpawnPointsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SpawnPointsConfig__readColors", 
    "_SpawnPointsConfig__readVisualsPath", 
    "createFromXML", 
    "getColor", 
    "getVisualPath", 
    "overTerrainHeight", 
    "size"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig.createFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMyOwn, isConfirmed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig.getVisualPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positionNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig.overTerrainHeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Maps and Environment, Resources and Configuration

### dyn_objects_cache._SpawnPointsConfig.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### dyn_objects_cache._StPatrickLootEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._PrefabsReader"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._StrongholdDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

**Additional Topics:** Clans and Team Play

### dyn_objects_cache._StrongholdDynObjects.getInspiringEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._StrongholdDynObjects"
}

**Additional Topics:** Clans and Team Play, Visual Effects

### dyn_objects_cache._StrongholdDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._StrongholdDynObjects"
}

**Additional Topics:** Clans and Team Play

### dyn_objects_cache._TeamRelatedEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ALLY_SUB_NAME", 
    "_ENEMY_SUB_NAME", 
    "_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### dyn_objects_cache._TerrainCircleSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TerrainCircleSettings(modelPath, color, enableAccurateCollision, enableWaterCollision, maxUpdateInterval, overTerrainHeight, cutOffDistance, cutOffAngle, minHeight, maxHeight)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "color", 
    "cutOffAngle", 
    "cutOffDistance", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "maxHeight", 
    "maxUpdateInterval", 
    "minHeight", 
    "modelPath", 
    "overTerrainHeight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Maps and Environment, Battle Modes and Scenarios, File System and Packages, Resources and Configuration

### dyn_objects_cache._TerrainCircleSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TerrainCircleSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TerrainCircleSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.color

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.cutOffAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.cutOffDistance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.enableAccurateCollision

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.enableWaterCollision

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.maxHeight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.maxUpdateInterval

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.minHeight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._TerrainCircleSettings.modelPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, Maps and Environment, Resources and Configuration

### dyn_objects_cache._TerrainCircleSettings.overTerrainHeight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache._VehicleRespawnEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._PrefabsReader"
  ]
}

**Additional Topics:** Visual Effects, Vehicles

### dyn_objects_cache._VehicleUpgradeEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

**Additional Topics:** Visual Effects, Vehicles

### dyn_objects_cache._addPrecacheCandidate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prerequisites, modelName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache._createAirDrop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, prerequisites)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache._createDropPlane

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, prerequisites)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache._createLoots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection, typeSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache._createScenarioEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### dyn_objects_cache._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### dyn_objects_cache._parseEffectSubsection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection, sectionKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache.collectDynObjCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache.createTerrainCircleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### dyn_objects_cache.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache.isRendererPipelineDeferred

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### dyn_objects_cache.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### dyn_objects_cache.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache.registerDynObjCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, dynCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dyn_objects_cache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dyn_objects_cache.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dyn_objects_cache._Loot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._Loot - **DECLARES_PROPERTY** -> dyn_objects_cache._Loot.prefab (Runtime property descriptor)
- dyn_objects_cache._Loot - **DECLARES_METHOD** -> dyn_objects_cache._Loot._make (Runtime class dictionary)
- dyn_objects_cache._Loot - **DECLARES_METHOD** -> dyn_objects_cache._Loot._replace (Runtime class dictionary)
- dyn_objects_cache._Loot - **DECLARES_METHOD** -> dyn_objects_cache._Loot._asdict (Runtime class dictionary)
- dyn_objects_cache._Loot - **DECLARES_PROPERTY** -> dyn_objects_cache._Loot.prefabPickup (Runtime property descriptor)
- dyn_objects_cache._BattleRoyaleBotDeliveryMarkerArea - **INHERITS** -> dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._MinesDestroyEffect - **INHERITS** -> dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._EpicMinesIdleEffect - **INHERITS** -> dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache.DynObjectsBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> dyn_objects_cache.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> dyn_objects_cache.DynObjectsBase.clear (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> dyn_objects_cache.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> dyn_objects_cache.DynObjectsBase.init (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> dyn_objects_cache.DynObjectsBase.destroy (Runtime class dictionary)
- dyn_objects_cache._SimpleEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._TeamRelatedEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._StPatrickLootEffect - **INHERITS** -> dyn_objects_cache._PrefabsReader (Runtime class __bases__)
- dyn_objects_cache._BerserkerTurretEffect - **INHERITS** -> dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._VehicleRespawnEffects - **INHERITS** -> dyn_objects_cache._PrefabsReader (Runtime class __bases__)
- dyn_objects_cache._FireCircleEffects - **INHERITS** -> dyn_objects_cache._PrefabsReader (Runtime class __bases__)
- dyn_objects_cache.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects - **INHERITS** -> dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- dyn_objects_cache._FeatureDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._FeatureDynObjects.destroy (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._FeatureDynObjects.clear (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._FeatureDynObjects._init (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._FeatureDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **INHERITS** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getVehicleUpgradeEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getKamikazeActivatedEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getTrapPointEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getLoots (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getBotClingDeliveryEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getMinesEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getVehicleRespawnEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getBerserkerEffects (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getRepairPointEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects._BattleRoyaleDynObjects__onResourcesLoaded (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getDropPlane (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.clear (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getAirDrop (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getStPatrickLootEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.destroy (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_PROPERTY** -> dyn_objects_cache._BattleRoyaleDynObjects._healPointKey (Runtime property descriptor)
- dyn_objects_cache._BattleRoyaleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryMarker (Runtime class dictionary)
- dyn_objects_cache._BerserkerEffects - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._BerserkerEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._BerserkerEffects.turretEffect (Runtime property descriptor)
- dyn_objects_cache._BerserkerEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._BerserkerEffects.transformPath (Runtime property descriptor)
- dyn_objects_cache._BerserkerEffects - **DECLARES_METHOD** -> dyn_objects_cache._BerserkerEffects._make (Runtime class dictionary)
- dyn_objects_cache._BerserkerEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._BerserkerEffects.hullEffect (Runtime property descriptor)
- dyn_objects_cache._BerserkerEffects - **DECLARES_METHOD** -> dyn_objects_cache._BerserkerEffects._replace (Runtime class dictionary)
- dyn_objects_cache._BerserkerEffects - **DECLARES_METHOD** -> dyn_objects_cache._BerserkerEffects._asdict (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._ScenariosEffect - **DECLARES_PROPERTY** -> dyn_objects_cache._ScenariosEffect.scaleRatio (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect - **DECLARES_METHOD** -> dyn_objects_cache._ScenariosEffect._make (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect - **DECLARES_METHOD** -> dyn_objects_cache._ScenariosEffect._replace (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect - **DECLARES_PROPERTY** -> dyn_objects_cache._ScenariosEffect.rate (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect - **DECLARES_METHOD** -> dyn_objects_cache._ScenariosEffect._asdict (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect - **DECLARES_PROPERTY** -> dyn_objects_cache._ScenariosEffect.offset (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect - **DECLARES_PROPERTY** -> dyn_objects_cache._ScenariosEffect.path (Runtime property descriptor)
- dyn_objects_cache._BattleRoyaleTrapPointEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleBotDeliveryEffect - **INHERITS** -> dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache - **IMPORTS** -> CGF (Runtime module namespace reference)
- dyn_objects_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- dyn_objects_cache._AirDrop - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._AirDrop - **DECLARES_METHOD** -> dyn_objects_cache._AirDrop._make (Runtime class dictionary)
- dyn_objects_cache._AirDrop - **DECLARES_METHOD** -> dyn_objects_cache._AirDrop._replace (Runtime class dictionary)
- dyn_objects_cache._AirDrop - **DECLARES_METHOD** -> dyn_objects_cache._AirDrop._asdict (Runtime class dictionary)
- dyn_objects_cache._AirDrop - **DECLARES_PROPERTY** -> dyn_objects_cache._AirDrop.dropAnimation (Runtime property descriptor)
- dyn_objects_cache._AirDrop - **DECLARES_PROPERTY** -> dyn_objects_cache._AirDrop.model (Runtime property descriptor)
- dyn_objects_cache._MinesIdleEffect - **INHERITS** -> dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- dyn_objects_cache._TerrainCircleSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_METHOD** -> dyn_objects_cache._TerrainCircleSettings._make (Runtime class dictionary)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.minHeight (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.enableWaterCollision (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_METHOD** -> dyn_objects_cache._TerrainCircleSettings._replace (Runtime class dictionary)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.maxUpdateInterval (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_METHOD** -> dyn_objects_cache._TerrainCircleSettings._asdict (Runtime class dictionary)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.cutOffAngle (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.cutOffDistance (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.maxHeight (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.color (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.modelPath (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.enableAccurateCollision (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings - **DECLARES_PROPERTY** -> dyn_objects_cache._TerrainCircleSettings.overTerrainHeight (Runtime property descriptor)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **INHERITS** -> dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.clear (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getHealPointEffect (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getInspiringEffect (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.destroy (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects - **DECLARES_PROPERTY** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects._healPointKey (Runtime property descriptor)
- dyn_objects_cache._DropPlane - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._DropPlane - **DECLARES_PROPERTY** -> dyn_objects_cache._DropPlane.sound (Runtime property descriptor)
- dyn_objects_cache._DropPlane - **DECLARES_METHOD** -> dyn_objects_cache._DropPlane._make (Runtime class dictionary)
- dyn_objects_cache._DropPlane - **DECLARES_METHOD** -> dyn_objects_cache._DropPlane._replace (Runtime class dictionary)
- dyn_objects_cache._DropPlane - **DECLARES_METHOD** -> dyn_objects_cache._DropPlane._asdict (Runtime class dictionary)
- dyn_objects_cache._DropPlane - **DECLARES_PROPERTY** -> dyn_objects_cache._DropPlane.flyAnimation (Runtime property descriptor)
- dyn_objects_cache._DropPlane - **DECLARES_PROPERTY** -> dyn_objects_cache._DropPlane.model (Runtime property descriptor)
- dyn_objects_cache._BattleRoyaleBotClingDeliveryEffect - **INHERITS** -> dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._MinesEffects - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._MinesEffects - **DECLARES_METHOD** -> dyn_objects_cache._MinesEffects._make (Runtime class dictionary)
- dyn_objects_cache._MinesEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._MinesEffects.placeMinesEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects - **DECLARES_METHOD** -> dyn_objects_cache._MinesEffects._replace (Runtime class dictionary)
- dyn_objects_cache._MinesEffects - **DECLARES_METHOD** -> dyn_objects_cache._MinesEffects._asdict (Runtime class dictionary)
- dyn_objects_cache._MinesEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._MinesEffects.plantEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._MinesEffects.blowUpEffectName (Runtime property descriptor)
- dyn_objects_cache._MinesEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._MinesEffects.idleEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._MinesEffects.destroyEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects - **DECLARES_PROPERTY** -> dyn_objects_cache._MinesEffects.activationEffect (Runtime property descriptor)
- dyn_objects_cache._KamikazeActivatedEffect - **INHERITS** -> dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._MinesPlantEffect - **INHERITS** -> dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._VehicleUpgradeEffect - **INHERITS** -> dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._EpicBattleDynObjects - **INHERITS** -> dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects (Runtime class __bases__)
- dyn_objects_cache._EpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._EpicBattleDynObjects.getMinesEffect (Runtime class dictionary)
- dyn_objects_cache._EpicBattleDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._EpicBattleDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> dyn_objects_cache._SpawnPointsConfig.getVisualPath (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> dyn_objects_cache._SpawnPointsConfig.getColor (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> dyn_objects_cache._SpawnPointsConfig.createFromXML (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_PROPERTY** -> dyn_objects_cache._SpawnPointsConfig.overTerrainHeight (Runtime property descriptor)
- dyn_objects_cache._SpawnPointsConfig - **DECLARES_PROPERTY** -> dyn_objects_cache._SpawnPointsConfig.size (Runtime property descriptor)
- dyn_objects_cache.BattleDynamicObjectsCache - **INHERITS** -> skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache (Runtime class __bases__)
- dyn_objects_cache.BattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.BattleDynamicObjectsCache.load (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.BattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.BattleDynamicObjectsCache.unload (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.BattleDynamicObjectsCache.destroy (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache - **DECLARES_METHOD** -> dyn_objects_cache.BattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleRepairPointEffect - **INHERITS** -> dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._KillCamEffectDynObjects - **INHERITS** -> dyn_objects_cache._FeatureDynObjects (Runtime class __bases__)
- dyn_objects_cache._KillCamEffectDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._KillCamEffectDynObjects._init (Runtime class dictionary)
- dyn_objects_cache - **IMPORTS** -> logging (Runtime module namespace reference)
- dyn_objects_cache._PointsOfInterestConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._PointsOfInterestConfig - **DECLARES_METHOD** -> dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab (Runtime class dictionary)
- dyn_objects_cache._PointsOfInterestConfig - **DECLARES_METHOD** -> dyn_objects_cache._PointsOfInterestConfig.getPrefabs (Runtime class dictionary)
- dyn_objects_cache._PointsOfInterestConfig - **DECLARES_METHOD** -> dyn_objects_cache._PointsOfInterestConfig.createFromXML (Runtime class dictionary)
- dyn_objects_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- dyn_objects_cache._StrongholdDynObjects - **INHERITS** -> dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- dyn_objects_cache._StrongholdDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._StrongholdDynObjects.getInspiringEffect (Runtime class dictionary)
- dyn_objects_cache._StrongholdDynObjects - **DECLARES_METHOD** -> dyn_objects_cache._StrongholdDynObjects.init (Runtime class dictionary)
- dyn_objects_cache - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- dyn_objects_cache._BerserkerHullEffect - **INHERITS** -> dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._PrefabsReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._PrefabsReader - **DECLARES_PROPERTY** -> dyn_objects_cache._PrefabsReader.prefabs (Runtime property descriptor)