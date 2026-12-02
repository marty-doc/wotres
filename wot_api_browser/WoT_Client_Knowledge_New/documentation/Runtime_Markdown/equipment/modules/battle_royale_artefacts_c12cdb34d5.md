# battle_royale_artefacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/battle_royale_artefacts
- **Objects:** 144
- **Updated:** 2026-12-02 10:57:49

## Objects

### battle_royale_artefacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/common/battle_royale_artefacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AdaptationHealthRestore", 
    "AfterburningBattleRoyale", 
    "ArcadeEquipmentConfigReader", 
    "AreaMarkerConfigReader", 
    "BRHealPoint", 
    "BRMinefield", 
    "BattleDescriptionConfigReader", 
    "Berserker", 
    "Bomber", 
    "BomberArcade", 
    "BomberArcadeWithOwnDamage", 
    "ConsumableSpawnBot", 
    "CorrodingShot", 
    "CountableConsumableConfigReader", 
    "DOTParams", 
    "Equipment", 
    "FireCircle", 
    "HOTParams", 
    "HealPointConfigReader", 
    "IS_CLIENT", 
    "InfluenceZone", 
    "Minefield", 
    "PREDEFINED_HEAL_GROUPS", 
    "R", 
    "RegenerationKit", 
    "Repairkit", 
    "RepairkitBattleRoyale", 
    "SERVER_TICK_LENGTH", 
    "SelfBuff", 
    "ShotPassion", 
    "Smoke", 
    "SmokeArcade", 
    "ThunderStrike", 
    "TooltipConfigReader", 
    "TrapPoint", 
    "Vector3", 
    "VehicleFactorsXmlReader", 
    "ZonesCircle", 
    "_ClientSpawnBotVisuals", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "division", 
    "getIntegralFormat", 
    "getNiceNumberFormat", 
    "i18n", 
    "stunConfig", 
    "text", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ATTACK_REASON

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ATTACK_REASON"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ATTACK_REASON"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.AdaptationHealthRestore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readBasicConfig", 
    "_readConfig", 
    "areaVisual", 
    "battleDescription", 
    "duration", 
    "immediatelyRestore", 
    "posteffectPrefab", 
    "restoringCoefficient", 
    "restoringCoefficientTeamMates", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Store and Purchases

### battle_royale_artefacts.AdaptationHealthRestore._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Store and Purchases

### battle_royale_artefacts.AdaptationHealthRestore._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Store and Purchases

### battle_royale_artefacts.AdaptationHealthRestore._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Resources and Configuration, Store and Purchases

### battle_royale_artefacts.AdaptationHealthRestore._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Resources and Configuration, Store and Purchases

### battle_royale_artefacts.AfterburningBattleRoyale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "consumeSeconds", 
    "deploySeconds", 
    "enginePowerFactor", 
    "maxSpeedFactor", 
    "rechargeSeconds", 
    "updateVehicleAttrFactors", 
    "vehicleRotationSpeed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.AfterburningBattleRoyale._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.AfterburningBattleRoyale._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.AfterburningBattleRoyale._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.AfterburningBattleRoyale.updateVehicleAttrFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale"
}

**Additional Topics:** Battle Logic, Vehicles

### battle_royale_artefacts.ArcadeEquipmentConfigReader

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Resources and Configuration

### battle_royale_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ArcadeEquipmentConfigReader"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Resources and Configuration

### battle_royale_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ArcadeEquipmentConfigReader"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Resources and Configuration

### battle_royale_artefacts.AreaMarkerConfigReader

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

**Additional Topics:** Battle Logic, Battle Interface and HUD, Resources and Configuration

### battle_royale_artefacts.AreaMarkerConfigReader.initMarkerInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AreaMarkerConfigReader"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Resources and Configuration

### battle_royale_artefacts.AreaMarkerConfigReader.readMarkerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.AreaMarkerConfigReader"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Resources and Configuration

### battle_royale_artefacts.BRHealPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "consumeAmmo", 
    "cooldownTime", 
    "depth", 
    "duration", 
    "expireByDamageReceived", 
    "healGroup", 
    "healPerTick", 
    "height", 
    "inactivationDelay", 
    "longDescription", 
    "longFilterAlert", 
    "radius", 
    "shortDescription", 
    "tickInterval", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.HealPointConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.BRHealPoint._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BRHealPoint"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.BRHealPoint._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BRHealPoint"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.BRMinefield

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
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
    "items.artefacts.Minefield", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.BRMinefield._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BRMinefield"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.BattleDescriptionConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BATTLE_DESCRIPTION_SLOTS", 
    "initBattleDescriptionSlots", 
    "readBattleDescriptionConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.BattleDescriptionConfigReader.initBattleDescriptionSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BattleDescriptionConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.BattleDescriptionConfigReader.readBattleDescriptionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BattleDescriptionConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Berserker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "dotParams"
  ], 
  "bases": [
    "battle_royale_artefacts.SelfBuff"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Berserker._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Berserker"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Berserker._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Berserker"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Bomber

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Bomber._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Bomber"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.BomberArcade

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "bombingMask", 
    "bombsNumber", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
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
    "maxApplyRadius", 
    "minApplyRadius", 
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
    "items.artefacts.Bomber", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic

### battle_royale_artefacts.BomberArcade._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BomberArcade"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Resources and Configuration

### battle_royale_artefacts.BomberArcadeWithOwnDamage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "_readOwnDamageConfig", 
    "abilityRadius", 
    "antepositions", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "bombingMask", 
    "bombsNumber", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "damageSpread", 
    "delay", 
    "deployTime", 
    "directHitRadius", 
    "gravity", 
    "heights", 
    "influenceZone", 
    "initOwnDamageParams", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "maxDamage", 
    "maxModuleDamage", 
    "minApplyRadius", 
    "minDamage", 
    "minModuleDamage", 
    "minStunTime", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "stunRadius", 
    "stunTime", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Bomber", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction

### battle_royale_artefacts.BomberArcadeWithOwnDamage._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction

### battle_royale_artefacts.BomberArcadeWithOwnDamage._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction

### battle_royale_artefacts.BomberArcadeWithOwnDamage._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Resources and Configuration

### battle_royale_artefacts.BomberArcadeWithOwnDamage._readOwnDamageConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Resources and Configuration

### battle_royale_artefacts.BomberArcadeWithOwnDamage.initOwnDamageParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction

### battle_royale_artefacts.ConsumableSpawnBot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaUsedPrefab", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "botLifeTime", 
    "botSpawnPointOffset", 
    "botType", 
    "botVehCompDescr", 
    "botXRayFactor", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "clientVisuals", 
    "consumeAmmo", 
    "cooldownTime", 
    "damageReductionRate", 
    "delay", 
    "disableAllyDamage", 
    "explosionByShoot", 
    "explosionDamage", 
    "explosionRadius", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.AreaMarkerConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ConsumableSpawnBot._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ConsumableSpawnBot"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ConsumableSpawnBot._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ConsumableSpawnBot"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.CorrodingShot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "canBeStoppedRepairKit", 
    "damagePercentAfterShot", 
    "dotEffectDuration", 
    "dotParams", 
    "effectsIndex", 
    "increaseFactors", 
    "tooltipMovie"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.CorrodingShot._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.CorrodingShot"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.CorrodingShot._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.CorrodingShot"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.CorrodingShot._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.CorrodingShot"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.CountableConsumableConfigReader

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

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.CountableConsumableConfigReader.initCountableConsumableSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.CountableConsumableConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.CountableConsumableConfigReader.readCountableConsumableConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.CountableConsumableConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.DOTParams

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.DOTParams._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.DOTParams"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Equipment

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Equipment._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Equipment.checkCompatibilityWithActiveEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Equipment.checkCompatibilityWithEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Equipment.doesDependOnOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

### battle_royale_artefacts.Equipment.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Equipment.offload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inventoryCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Equipment.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Equipment"
}

**Additional Topics:** Battle Logic, Vehicles

### battle_royale_artefacts.FireCircle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig"
  ], 
  "bases": [
    "battle_royale_artefacts.ZonesCircle", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.FireCircle._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.FireCircle"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.FireCircle._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.FireCircle"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.FireCircle._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.FireCircle"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.HOTParams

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.HOTParams._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.HOTParams"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.HealPointConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_HEAL_POINT_SLOTS", 
    "initHealPointSlots", 
    "readHealPointConfig"
  ], 
  "bases": [
    "items.artefacts.BuffConfigReader"
  ]
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.HealPointConfigReader.initHealPointSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.HealPointConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.HealPointConfigReader.readHealPointConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.HealPointConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Client-Server Communication

### battle_royale_artefacts.InfluenceZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_readConfig", 
    "componentName", 
    "debuffFactors", 
    "depth", 
    "dotParams", 
    "fireEffectName", 
    "height", 
    "hotParams", 
    "influenceType", 
    "radius", 
    "terrainResistance", 
    "timer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Maps and Environment

### battle_royale_artefacts.InfluenceZone._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.InfluenceZone"
}

**Additional Topics:** Battle Logic, Maps and Environment, Resources and Configuration

### battle_royale_artefacts.Minefield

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Minefield._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Minefield"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Resources and Configuration

### battle_royale_artefacts.RegenerationKit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "healGroup", 
    "healTime", 
    "healthRegenPerTick", 
    "initialHeal", 
    "tickInterval"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.RegenerationKit._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.RegenerationKit"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.RegenerationKit._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.RegenerationKit"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.RegenerationKit._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.RegenerationKit"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Repairkit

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Repairkit._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Repairkit"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.RepairkitBattleRoyale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.Repairkit", 
    "items.artefacts.CountableConsumableConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.RepairkitBattleRoyale._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.RepairkitBattleRoyale"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Timers and Scheduling

### battle_royale_artefacts.SelfBuff

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "cooldownTime", 
    "duration", 
    "increaseFactors", 
    "longDescription", 
    "longFilterAlert", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.SelfBuff._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.SelfBuff"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.SelfBuff._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.SelfBuff"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.SelfBuff._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.SelfBuff"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.ShotPassion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readBasicConfig", 
    "_readConfig", 
    "affectingAbilities", 
    "battleDescription", 
    "cooldownTime", 
    "damageIncreasePerShot", 
    "duration", 
    "enableHEDamage", 
    "enableRamDamage", 
    "enableThunderStrikeDamageIncrease", 
    "increaseFactors", 
    "maxDamageIncreasePerShot", 
    "posteffectPrefab"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ShotPassion._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ShotPassion"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ShotPassion._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ShotPassion"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ShotPassion._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ShotPassion"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.ShotPassion._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ShotPassion"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Smoke

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_readConfig", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "consumeAmmo", 
    "cooldownTime", 
    "deltaDelayRange", 
    "dispersionRadius", 
    "dotParams", 
    "expandedHeight", 
    "expandedRadius", 
    "expansionDuration", 
    "heightUpFraction", 
    "longDescription", 
    "longFilterAlert", 
    "minDelay", 
    "noOwner", 
    "orthogonalDir", 
    "postEffectTeams", 
    "projectilesNumber", 
    "randomizeDuration", 
    "shellCompactDescr", 
    "shortDescription", 
    "shotSoundPreDelay", 
    "smokeEffectNameAlly", 
    "smokeEffectNameEnemy", 
    "smokeModelName", 
    "smokeOpacity", 
    "startHeight", 
    "startRadius", 
    "tooltipIdentifiers", 
    "totalDuration", 
    "vignetteColor", 
    "vignetteIntensity", 
    "visionRadiusFactor", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.SmokeConfigReader"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects

### battle_royale_artefacts.Smoke._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Smoke"
}

**Additional Topics:** Battle Logic, Visual Effects, Resources and Configuration

### battle_royale_artefacts.SmokeArcade

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "deltaDelayRange", 
    "dispersionRadius", 
    "dotParams", 
    "expandedHeight", 
    "expandedRadius", 
    "expansionDuration", 
    "heightUpFraction", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "minDelay", 
    "noOwner", 
    "orthogonalDir", 
    "postEffectTeams", 
    "projectilesNumber", 
    "randomizeDuration", 
    "shellCompactDescr", 
    "shortDescription", 
    "shotSoundPreDelay", 
    "smokeEffectNameAlly", 
    "smokeEffectNameEnemy", 
    "smokeModelName", 
    "smokeOpacity", 
    "startHeight", 
    "startRadius", 
    "tooltipIdentifiers", 
    "totalDuration", 
    "vignetteColor", 
    "vignetteIntensity", 
    "visionRadiusFactor", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Smoke", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects

### battle_royale_artefacts.SmokeArcade._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.SmokeArcade"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects

### battle_royale_artefacts.SmokeArcade._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.SmokeArcade"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects, Resources and Configuration

### battle_royale_artefacts.ThunderStrike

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ThunderStrike._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ThunderStrike"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.ThunderStrike._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ThunderStrike"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.TooltipConfigReader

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

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.TooltipConfigReader.initTooltipInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.TooltipConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.TooltipConfigReader.readTooltipInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.TooltipConfigReader"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.TrapPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "influenceZone"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.TrapPoint._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.TrapPoint"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.TrapPoint._prepareDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.TrapPoint"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.TrapPoint._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.TrapPoint"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### battle_royale_artefacts.Vector3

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

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic, Store and Purchases

### battle_royale_artefacts.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic, Controls and Input

### battle_royale_artefacts.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic, Controls and Input

### battle_royale_artefacts.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic, Store and Purchases

### battle_royale_artefacts.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.VehicleFactorsXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleFactorsXmlReader__readerImpl", 
    "readFactors"
  ], 
  "bases": [
    "items.artefacts.CommonXmlSectionReader"
  ]
}

**Additional Topics:** Battle Logic, Vehicles

### battle_royale_artefacts.VehicleFactorsXmlReader.readFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsection_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.VehicleFactorsXmlReader"
}

**Additional Topics:** Battle Logic, Vehicles

### battle_royale_artefacts.ZonesCircle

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

**Additional Topics:** Battle Logic, Maps and Environment

### battle_royale_artefacts.ZonesCircle._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ZonesCircle"
}

**Additional Topics:** Battle Logic, Maps and Environment

### battle_royale_artefacts.ZonesCircle._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale_artefacts.ZonesCircle"
}

**Additional Topics:** Battle Logic, Maps and Environment, Resources and Configuration

### battle_royale_artefacts._ClientSpawnBotVisuals

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "deliveringAnimationDuration", 
    "deliveringAnimationStartDelay", 
    "highlightDelay", 
    "markerPositionOffset", 
    "markerScale"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication

### battle_royale_artefacts.getIntegralFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.getNiceNumberFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### battle_royale_artefacts.text

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Localization and Text

## Relationships

- battle_royale_artefacts.RepairkitBattleRoyale - **INHERITS** -> items.artefacts.Repairkit (Runtime class __bases__)
- battle_royale_artefacts.RepairkitBattleRoyale - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RepairkitBattleRoyale - **DECLARES_METHOD** -> battle_royale_artefacts.RepairkitBattleRoyale._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.set (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.flatDistTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.distTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.pitch (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.distSqrTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.cross2D (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.scale (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.angle (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.setVector (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.yaw (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.getVector (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.isZero (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.lengthSquared (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.tuple (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.normalise (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.setPitchYaw (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.isReference (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.z (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.list (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.signedAngle (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.flatDistSqrTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.length (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.y (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_PROPERTY** -> battle_royale_artefacts.Vector3.x (Runtime property descriptor)
- battle_royale_artefacts.Vector3 - **DECLARES_METHOD** -> battle_royale_artefacts.Vector3.dot (Runtime class dictionary)
- battle_royale_artefacts.CorrodingShot - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.CorrodingShot - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.CorrodingShot - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.CorrodingShot - **DECLARES_METHOD** -> battle_royale_artefacts.CorrodingShot._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.CorrodingShot - **DECLARES_METHOD** -> battle_royale_artefacts.CorrodingShot._getDescription (Runtime class dictionary)
- battle_royale_artefacts.CorrodingShot - **DECLARES_METHOD** -> battle_royale_artefacts.CorrodingShot._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment._readBasicConfig (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment.extraName (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment.offload (Runtime class dictionary)
- battle_royale_artefacts.Equipment - **DECLARES_METHOD** -> battle_royale_artefacts.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- battle_royale_artefacts.InfluenceZone - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.InfluenceZone - **DECLARES_METHOD** -> battle_royale_artefacts.InfluenceZone._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ZonesCircle - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ZonesCircle - **DECLARES_METHOD** -> battle_royale_artefacts.ZonesCircle._getDescription (Runtime class dictionary)
- battle_royale_artefacts.ZonesCircle - **DECLARES_METHOD** -> battle_royale_artefacts.ZonesCircle._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BattleDescriptionConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.BattleDescriptionConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.BattleDescriptionConfigReader.readBattleDescriptionConfig (Runtime class dictionary)
- battle_royale_artefacts.BattleDescriptionConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.BattleDescriptionConfigReader.initBattleDescriptionSlots (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **INHERITS** -> items.artefacts.Bomber (Runtime class __bases__)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **DECLARES_METHOD** -> battle_royale_artefacts.BomberArcadeWithOwnDamage._readOwnDamageConfig (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **DECLARES_METHOD** -> battle_royale_artefacts.BomberArcadeWithOwnDamage._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **DECLARES_METHOD** -> battle_royale_artefacts.BomberArcadeWithOwnDamage._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **DECLARES_METHOD** -> battle_royale_artefacts.BomberArcadeWithOwnDamage._getDescription (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage - **DECLARES_METHOD** -> battle_royale_artefacts.BomberArcadeWithOwnDamage.initOwnDamageParams (Runtime class dictionary)
- battle_royale_artefacts.HealPointConfigReader - **INHERITS** -> items.artefacts.BuffConfigReader (Runtime class __bases__)
- battle_royale_artefacts.HealPointConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.HealPointConfigReader.readHealPointConfig (Runtime class dictionary)
- battle_royale_artefacts.HealPointConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.HealPointConfigReader.initHealPointSlots (Runtime class dictionary)
- battle_royale_artefacts.BRHealPoint - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint - **INHERITS** -> items.artefacts.HealPointConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint - **DECLARES_METHOD** -> battle_royale_artefacts.BRHealPoint._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.BRHealPoint - **DECLARES_METHOD** -> battle_royale_artefacts.BRHealPoint._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Repairkit - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Repairkit - **DECLARES_METHOD** -> battle_royale_artefacts.Repairkit._readConfig (Runtime class dictionary)
- battle_royale_artefacts._ClientSpawnBotVisuals - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale_artefacts.AdaptationHealthRestore._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale_artefacts.AdaptationHealthRestore._getDescription (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale_artefacts.AdaptationHealthRestore._readBasicConfig (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale_artefacts.AdaptationHealthRestore._readConfig (Runtime class dictionary)
- battle_royale_artefacts.SmokeArcade - **INHERITS** -> items.artefacts.Smoke (Runtime class __bases__)
- battle_royale_artefacts.SmokeArcade - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SmokeArcade - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SmokeArcade - **DECLARES_METHOD** -> battle_royale_artefacts.SmokeArcade._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.SmokeArcade - **DECLARES_METHOD** -> battle_royale_artefacts.SmokeArcade._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BomberArcade - **INHERITS** -> items.artefacts.Bomber (Runtime class __bases__)
- battle_royale_artefacts.BomberArcade - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcade - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcade - **DECLARES_METHOD** -> battle_royale_artefacts.BomberArcade._readConfig (Runtime class dictionary)
- battle_royale_artefacts - **IMPORTS** -> items._xml (Runtime module namespace reference)
- battle_royale_artefacts.RegenerationKit - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.RegenerationKit - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RegenerationKit - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RegenerationKit - **DECLARES_METHOD** -> battle_royale_artefacts.RegenerationKit._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.RegenerationKit - **DECLARES_METHOD** -> battle_royale_artefacts.RegenerationKit._getDescription (Runtime class dictionary)
- battle_royale_artefacts.RegenerationKit - **DECLARES_METHOD** -> battle_royale_artefacts.RegenerationKit._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ShotPassion - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ShotPassion - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ShotPassion - **DECLARES_METHOD** -> battle_royale_artefacts.ShotPassion._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion - **DECLARES_METHOD** -> battle_royale_artefacts.ShotPassion._readBasicConfig (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion - **DECLARES_METHOD** -> battle_royale_artefacts.ShotPassion._getDescription (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion - **DECLARES_METHOD** -> battle_royale_artefacts.ShotPassion._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Berserker - **INHERITS** -> battle_royale_artefacts.SelfBuff (Runtime class __bases__)
- battle_royale_artefacts.Berserker - **DECLARES_METHOD** -> battle_royale_artefacts.Berserker._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.Berserker - **DECLARES_METHOD** -> battle_royale_artefacts.Berserker._readConfig (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.AfterburningBattleRoyale - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AfterburningBattleRoyale - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AfterburningBattleRoyale - **DECLARES_METHOD** -> battle_royale_artefacts.AfterburningBattleRoyale._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale - **DECLARES_METHOD** -> battle_royale_artefacts.AfterburningBattleRoyale._getDescription (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale - **DECLARES_METHOD** -> battle_royale_artefacts.AfterburningBattleRoyale._readConfig (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale - **DECLARES_METHOD** -> battle_royale_artefacts.AfterburningBattleRoyale.updateVehicleAttrFactors (Runtime class dictionary)
- battle_royale_artefacts.DOTParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.DOTParams - **DECLARES_METHOD** -> battle_royale_artefacts.DOTParams._readConfig (Runtime class dictionary)
- battle_royale_artefacts.AreaMarkerConfigReader - **INHERITS** -> items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AreaMarkerConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.AreaMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- battle_royale_artefacts.AreaMarkerConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.AreaMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- battle_royale_artefacts.VehicleFactorsXmlReader - **INHERITS** -> items.artefacts.CommonXmlSectionReader (Runtime class __bases__)
- battle_royale_artefacts.VehicleFactorsXmlReader - **DECLARES_METHOD** -> battle_royale_artefacts.VehicleFactorsXmlReader.readFactors (Runtime class dictionary)
- battle_royale_artefacts.ConsumableSpawnBot - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot - **INHERITS** -> items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot - **DECLARES_METHOD** -> battle_royale_artefacts.ConsumableSpawnBot._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ConsumableSpawnBot - **DECLARES_METHOD** -> battle_royale_artefacts.ConsumableSpawnBot._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.FireCircle - **INHERITS** -> battle_royale_artefacts.ZonesCircle (Runtime class __bases__)
- battle_royale_artefacts.FireCircle - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.FireCircle - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.FireCircle - **DECLARES_METHOD** -> battle_royale_artefacts.FireCircle._readConfig (Runtime class dictionary)
- battle_royale_artefacts.FireCircle - **DECLARES_METHOD** -> battle_royale_artefacts.FireCircle._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.FireCircle - **DECLARES_METHOD** -> battle_royale_artefacts.FireCircle._getDescription (Runtime class dictionary)
- battle_royale_artefacts - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- battle_royale_artefacts.Smoke - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Smoke - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Smoke - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Smoke - **INHERITS** -> items.artefacts.SmokeConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Smoke - **DECLARES_METHOD** -> battle_royale_artefacts.Smoke._readConfig (Runtime class dictionary)
- battle_royale_artefacts - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- battle_royale_artefacts.Bomber - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Bomber - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Bomber - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Bomber - **INHERITS** -> items.artefacts.BomberConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Bomber - **DECLARES_METHOD** -> battle_royale_artefacts.Bomber._readConfig (Runtime class dictionary)
- battle_royale_artefacts.HOTParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.HOTParams - **DECLARES_METHOD** -> battle_royale_artefacts.HOTParams._readConfig (Runtime class dictionary)
- battle_royale_artefacts - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale_artefacts.SelfBuff - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff - **DECLARES_METHOD** -> battle_royale_artefacts.SelfBuff._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.SelfBuff - **DECLARES_METHOD** -> battle_royale_artefacts.SelfBuff._getDescription (Runtime class dictionary)
- battle_royale_artefacts.SelfBuff - **DECLARES_METHOD** -> battle_royale_artefacts.SelfBuff._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ThunderStrike - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike - **DECLARES_METHOD** -> battle_royale_artefacts.ThunderStrike._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ThunderStrike - **DECLARES_METHOD** -> battle_royale_artefacts.ThunderStrike._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.BRMinefield - **INHERITS** -> items.artefacts.Minefield (Runtime class __bases__)
- battle_royale_artefacts.BRMinefield - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRMinefield - **DECLARES_METHOD** -> battle_royale_artefacts.BRMinefield._readConfig (Runtime class dictionary)
- battle_royale_artefacts.CountableConsumableConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.CountableConsumableConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.CountableConsumableConfigReader.readCountableConsumableConfig (Runtime class dictionary)
- battle_royale_artefacts.CountableConsumableConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.CountableConsumableConfigReader.initCountableConsumableSlots (Runtime class dictionary)
- battle_royale_artefacts.TooltipConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.TooltipConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.TooltipConfigReader.initTooltipInformation (Runtime class dictionary)
- battle_royale_artefacts.TooltipConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.TooltipConfigReader.readTooltipInformation (Runtime class dictionary)
- battle_royale_artefacts.ArcadeEquipmentConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- battle_royale_artefacts.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> battle_royale_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- battle_royale_artefacts.TrapPoint - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.TrapPoint - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.TrapPoint - **INHERITS** -> battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.TrapPoint - **DECLARES_METHOD** -> battle_royale_artefacts.TrapPoint._getDescription (Runtime class dictionary)
- battle_royale_artefacts.TrapPoint - **DECLARES_METHOD** -> battle_royale_artefacts.TrapPoint._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.TrapPoint - **DECLARES_METHOD** -> battle_royale_artefacts.TrapPoint._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.ATTACK_REASON - **DECLARES_METHOD** -> battle_royale_artefacts.ATTACK_REASON.getIndex (Runtime class dictionary)
- battle_royale_artefacts.ATTACK_REASON - **DECLARES_METHOD** -> battle_royale_artefacts.ATTACK_REASON.getValue (Runtime class dictionary)
- battle_royale_artefacts.Minefield - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Minefield - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Minefield - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Minefield - **INHERITS** -> items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Minefield - **DECLARES_METHOD** -> battle_royale_artefacts.Minefield._readConfig (Runtime class dictionary)