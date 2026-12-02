# renewable_subscription_common.settings_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/renewable_subscription_common.settings_helpers
- **Objects:** 82
- **Updated:** 2026-12-02 11:22:33

## Objects

### renewable_subscription_common.settings_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/renewable_subscription_common/settings_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BattleParams", 
    "ONE_HOUR", 
    "SpecificModelProvider", 
    "SubscriptionSettingsStorage", 
    "WotPlusTier", 
    "_GlobalModelProvider", 
    "_ModelProvider", 
    "_logger", 
    "absolute_import", 
    "division", 
    "getCurrentModelTierSettings", 
    "getModelTierSettings", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.BattleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.ONE_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SpecificModelProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_modelRef", 
    "getModelRef"
  ], 
  "bases": [
    "renewable_subscription_common.settings_helpers._ModelProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SpecificModelProvider.getModelRef

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SpecificModelProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "_getCurrentTierSettings", 
    "_getEnabledTierSettings", 
    "_getFeatureAvailability", 
    "_getSpecificTierSettings", 
    "_modelProvider", 
    "_tierID", 
    "getAdditionalXPBonusConfig", 
    "getAdditionalXPBonusCount", 
    "getAllProductCodes", 
    "getBadgesConfig", 
    "getBattleBonusesFeatureFactors", 
    "getBattlePassVehiclePointsListForMode", 
    "getBestBattlePassBonusTier", 
    "getCrewXPPerMinute", 
    "getDailyAttendanceQuestPrefix", 
    "getDefCrewXPPerMinute", 
    "getEnabledBadges", 
    "getExcludedMapsCount", 
    "getExclusiveVehicleConfig", 
    "getExclusiveVehicles", 
    "getExclusiveVehiclesCount", 
    "getGoldReserveGain", 
    "getMaxGoldReserveCapacity", 
    "getProBoostApplicableVehiclesLimit", 
    "getProBoostBonusFactors", 
    "getProBoostCompatibleVehicles", 
    "getProBoostCooldown", 
    "getProBoostExcludedTags", 
    "getProductCodesForTier", 
    "getTierAvailableFeatures", 
    "hasVehicleProBoostExcludedTags", 
    "isAdditionalXPBonusAvailable", 
    "isAdditionalXPBonusEnabled", 
    "isBadgesAvailable", 
    "isBadgesEnabled", 
    "isBattleBonusesAvailable", 
    "isBattleBonusesEnabled", 
    "isBattlePassBonusIncludedInAnyTier", 
    "isBattlePassFeatureAvailable", 
    "isBattlePassFeatureEnabled", 
    "isCrewAssistantAvailable", 
    "isCrewAssistantEnabled", 
    "isDailyAttendanceFeatureAvailable", 
    "isDailyAttendanceFeatureEnabled", 
    "isEnabledForSteam", 
    "isExcludedMapFeatureAvailable", 
    "isExcludedMapFeatureEnabled", 
    "isExclusiveVehicleAvailable", 
    "isExclusiveVehicleEnabled", 
    "isFreeDeluxeEquipmentDemountingAvailable", 
    "isFreeDeluxeEquipmentDemountingEnabled", 
    "isFreeEquipmentDemountingAvailable", 
    "isFreeEquipmentDemountingEnabled", 
    "isGoldReserveFeatureAvailable", 
    "isGoldReserveFeatureEnabled", 
    "isOptionalDevicesAssistantAvailable", 
    "isOptionalDevicesAssistantEnabled", 
    "isPassiveCrewXPAvailable", 
    "isPassiveCrewXPEnabled", 
    "isProBoostFeatureAvailable", 
    "isProBoostFeatureEnabled", 
    "isProductEnabledForSteam", 
    "isRenewableSubscriptionEnabled", 
    "isServiceRecordCustomizationAvailable", 
    "isServiceRecordCustomizationEnabled", 
    "isVehicleProBoostCompatible", 
    "iterTier", 
    "reverseIterTiers", 
    "updateTierID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getCurrentTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getEnabledTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getFeatureAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getSpecificTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAllProductCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBadgesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Resources and Configuration, Vehicles

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getEnabledBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExcludedMapsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getGoldReserveGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleType, battleModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostBonusFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCooldown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProductCodesForTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getTierAvailableFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProductEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.iterTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.reverseIterTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.updateTierID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers._GlobalModelProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getModelRef"
  ], 
  "bases": [
    "renewable_subscription_common.settings_helpers._ModelProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers._GlobalModelProvider.getModelRef

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers._GlobalModelProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers._ModelProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getModelRef"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers._ModelProvider.getModelRef

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.settings_helpers._ModelProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers._logger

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.getCurrentModelTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.getModelTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.settings_helpers.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- renewable_subscription_common.settings_helpers._GlobalModelProvider - **INHERITS** -> renewable_subscription_common.settings_helpers._ModelProvider (Runtime class __bases__)
- renewable_subscription_common.settings_helpers._GlobalModelProvider - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers._GlobalModelProvider.getModelRef (Runtime class dictionary)
- renewable_subscription_common.settings_helpers._ModelProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.settings_helpers._ModelProvider - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers._ModelProvider.getModelRef (Runtime class dictionary)
- renewable_subscription_common.settings_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- renewable_subscription_common.settings_helpers.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.settings_helpers - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- renewable_subscription_common.settings_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.settings_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- renewable_subscription_common.settings_helpers.SpecificModelProvider - **INHERITS** -> renewable_subscription_common.settings_helpers._ModelProvider (Runtime class __bases__)
- renewable_subscription_common.settings_helpers.SpecificModelProvider - **DECLARES_METHOD** -> renewable_subscription_common.settings_helpers.SpecificModelProvider.getModelRef (Runtime class dictionary)
- renewable_subscription_common.settings_helpers - **IMPORTS** -> typing (Runtime module namespace reference)