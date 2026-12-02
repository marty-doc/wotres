# renewable_subscription_common.schema

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/renewable_subscription_common.schema
- **Objects:** 85
- **Updated:** 2026-12-02 11:22:33

## Objects

### renewable_subscription_common.schema

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/renewable_subscription_common/schema.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "Features", 
    "GameParamsSchema", 
    "GameParamsScopeFlags", 
    "IS_CLIENT", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "VEHICLE_CLASSES", 
    "_AdditionalXPBonusFeatureModel", 
    "_BPpoints", 
    "_BPpointsOverride", 
    "_BadgesFeatureModel", 
    "_BattleBonusesFeatureModel", 
    "_BattlePassFeature", 
    "_BonusFactors", 
    "_CompatibleVehicles", 
    "_CrewAssistantFeature", 
    "_CustomCompensation", 
    "_Customization", 
    "_DailyAttendanceFeatureModel", 
    "_ExcludedMapFeatureModel", 
    "_ExclusiveVehicle", 
    "_ExclusiveVehicleFeatureModel", 
    "_FeatureModel", 
    "_FreeEquipmentDemountingFeatureModel", 
    "_GoldReserveFeatureModel", 
    "_OptionalDevicesAssistantFeature", 
    "_PassiveCrewXPFeatureModel", 
    "_ProBoostFeatureModel", 
    "_ReserveGainsPerBattle", 
    "_ServiceRecordCustomizationFeature", 
    "_SubscriptionFeaturesModel", 
    "_SubscriptionFeaturesModelType", 
    "_SubscriptionFeaturesSchema", 
    "_SubscriptionFullModel", 
    "_TierFeatureModel", 
    "_TierModel", 
    "_additionalXPBonusFeatureSchema", 
    "_badgesFeatureSchema", 
    "_battleBonusesFeatureSchema", 
    "_battlePassFeatureSchema", 
    "_bonusFactorsSchema", 
    "_bpPointsOverrideSchema", 
    "_bpPointsSchema", 
    "_checkUniqListItems", 
    "_compatibleVehiclesSchema", 
    "_createBPpointsListField", 
    "_crewAssistantFeatureSchema", 
    "_customCompensationSchema", 
    "_customizationSchema", 
    "_dailyAttendanceFeatureSchema", 
    "_excludedMapFeatureSchema", 
    "_exclusiveVehicleFeatureSchema", 
    "_exclusiveVehicleSchema", 
    "_freeEquipmentDemountingFeatureSchema", 
    "_goldReserveFeatureSchema", 
    "_logger", 
    "_optionalDevicesAssistantFeatureSchema", 
    "_passiveCrewXPFeatureSchema", 
    "_proBoostFeatureSchema", 
    "_reserveGainsPerBattleTypeSchema", 
    "_serviceRecordCustomizationFeatureSchema", 
    "_subscriptionFeaturesSchema", 
    "_tierFeatureSchema", 
    "_tierSchema", 
    "_validateStyle", 
    "_validateVehicle", 
    "absolute_import", 
    "clientFilter", 
    "constants", 
    "d2m_fields", 
    "exceptions", 
    "getAllIntergatedGameModes", 
    "iteritems", 
    "logging", 
    "models", 
    "renewableSubscriptionsConfigSchema", 
    "schemas", 
    "typing", 
    "validate", 
    "validateCustomizationItem", 
    "vehicles"
  ]
}

### renewable_subscription_common.schema.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ADDITIONAL_XP", 
    "ALL", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS", 
    "CREW_ASSISTANT", 
    "DAILY_ATTENDANCE", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_RESERVE", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PASSIVE_CREW_XP", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.schema.GameParamsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### renewable_subscription_common.schema.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.schema.GameParamsSchema"
}

### renewable_subscription_common.schema.GameParamsScopeFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### renewable_subscription_common.schema.GameParamsScopeFlags._member_type_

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
  "owner_class": "renewable_subscription_common.schema.GameParamsScopeFlags"
}

**Additional Topics:** Localization and Text

### renewable_subscription_common.schema.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### renewable_subscription_common.schema.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.schema.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.schema._AdditionalXPBonusFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "applyCount", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._AdditionalXPBonusFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._AdditionalXPBonusFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._BPpoints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_vehicleIntCDtoPoints", 
    "arenaBonusType", 
    "getPointsForVehicle", 
    "loss", 
    "overrides", 
    "win"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._BPpoints.getPointsForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BPpoints"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.schema._BPpointsOverride

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "loss", 
    "vehicle", 
    "win"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._BadgesFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "badgeIDs", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._BadgesFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BadgesFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._BattleBonusesFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "bonusFactors", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### renewable_subscription_common.schema._BattleBonusesFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BattleBonusesFeatureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### renewable_subscription_common.schema._BattlePassFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_bonusTypeToPoints", 
    "_getArenaBonusTypeIdByName", 
    "checkBPIntegratedModes", 
    "checkUniqArenaBonusTypes", 
    "getFeatureID", 
    "getVehiclePointListsForMode", 
    "points"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Logic

### renewable_subscription_common.schema._BattlePassFeature._getArenaBonusTypeIdByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature"
}

**Additional Topics:** Battle Logic

### renewable_subscription_common.schema._BattlePassFeature.checkBPIntegratedModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, modelsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### renewable_subscription_common.schema._BattlePassFeature.checkUniqArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, modelsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature"
}

**Additional Topics:** Battle Logic

### renewable_subscription_common.schema._BattlePassFeature.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature"
}

**Additional Topics:** Battle Logic

### renewable_subscription_common.schema._BattlePassFeature.getVehiclePointListsForMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicles

### renewable_subscription_common.schema._BonusFactors

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "creditsFactor", 
    "crewXPFactor", 
    "freeXPFactor", 
    "xpFactor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._CompatibleVehicles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "excludedLevels", 
    "tankClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicles

### renewable_subscription_common.schema._CrewAssistantFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Crew and Skills

### renewable_subscription_common.schema._CrewAssistantFeature.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._CrewAssistantFeature"
}

**Additional Topics:** Crew and Skills

### renewable_subscription_common.schema._CustomCompensation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "credits", 
    "gold"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._Customization

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "customCompensation", 
    "styleId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### renewable_subscription_common.schema._DailyAttendanceFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getFeatureID", 
    "questPrefix"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._DailyAttendanceFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._DailyAttendanceFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._ExcludedMapFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "count", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._ExcludedMapFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._ExcludedMapFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._ExclusiveVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vehicleIntCD", 
    "customization", 
    "getVehicleIntCD", 
    "noCrew", 
    "vehicleName"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicles

### renewable_subscription_common.schema._ExclusiveVehicle.getVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._ExclusiveVehicle"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.schema._ExclusiveVehicleFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "enabled", 
    "exclusiveVehicles", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### renewable_subscription_common.schema._ExclusiveVehicleFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._ExclusiveVehicleFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### renewable_subscription_common.schema._FeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_available", 
    "available", 
    "enabled", 
    "getFeatureID", 
    "setAvailable"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._FeatureModel.available

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.schema._FeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._FeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._FeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._FeatureModel.setAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._FeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "deluxeEnabled", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._GoldReserveFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "checkUniqArenaBonusTypes", 
    "getArenaTypeToGain", 
    "getFeatureID", 
    "maxCapacity", 
    "reserveGainsPerBattleType"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._GoldReserveFeatureModel.checkUniqArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, modelsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._GoldReserveFeatureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### renewable_subscription_common.schema._GoldReserveFeatureModel.getArenaTypeToGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._GoldReserveFeatureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### renewable_subscription_common.schema._GoldReserveFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._GoldReserveFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._OptionalDevicesAssistantFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._OptionalDevicesAssistantFeature.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._OptionalDevicesAssistantFeature"
}

### renewable_subscription_common.schema._PassiveCrewXPFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getFeatureID", 
    "xpPerMinute"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills

### renewable_subscription_common.schema._PassiveCrewXPFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._PassiveCrewXPFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills

### renewable_subscription_common.schema._ProBoostFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "applicableVehiclesLimit", 
    "bonusFactors", 
    "checkUniqueTankClasses", 
    "compatibleVehicles", 
    "cooldown", 
    "excludedTags", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._ProBoostFeatureModel.checkUniqueTankClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, modelsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._ProBoostFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### renewable_subscription_common.schema._ProBoostFeatureModel.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._ProBoostFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._ReserveGainsPerBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "arenaBonusType", 
    "draw", 
    "loss", 
    "minLevel", 
    "minTop", 
    "topType", 
    "win"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Logic

### renewable_subscription_common.schema._ServiceRecordCustomizationFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### renewable_subscription_common.schema._ServiceRecordCustomizationFeature.getFeatureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._ServiceRecordCustomizationFeature"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### renewable_subscription_common.schema._SubscriptionFeaturesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_availableFeatures", 
    "additionalXPBonusFeature", 
    "badgesFeature", 
    "battleBonusesFeature", 
    "battlePassFeature", 
    "crewAssistantFeature", 
    "dailyAttendanceFeature", 
    "excludedMapFeature", 
    "exclusiveVehicleFeature", 
    "freeEquipmentDemountingFeature", 
    "getAvailableFeatures", 
    "goldReserveFeature", 
    "optionalDevicesAssistantFeature", 
    "passiveCrewXPFeature", 
    "proBoostFeature", 
    "serviceRecordCustomizationFeature"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._SubscriptionFeaturesModel.getAvailableFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFeaturesModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._SubscriptionFeaturesModelType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._SubscriptionFeaturesSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "game_params_common.schema.GameParamsSchema"
  ]
}

### renewable_subscription_common.schema._SubscriptionFullModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initOverriddenTiers", 
    "_initTierSubscriptionCodes", 
    "_overriddenTiers", 
    "_tierProductCodes", 
    "enabled", 
    "enabledForSteam", 
    "getAllProductCodes", 
    "getTierProductCodes", 
    "getTierSettingsById", 
    "tiers"
  ], 
  "bases": [
    "renewable_subscription_common.schema._SubscriptionFeaturesModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._SubscriptionFullModel._initOverriddenTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._SubscriptionFullModel._initTierSubscriptionCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._SubscriptionFullModel.getAllProductCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel"
}

**Additional Topics:** Battle Modes and Scenarios, Store and Purchases

### renewable_subscription_common.schema._SubscriptionFullModel.getTierProductCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel"
}

**Additional Topics:** Battle Modes and Scenarios, Store and Purchases

### renewable_subscription_common.schema._SubscriptionFullModel.getTierSettingsById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### renewable_subscription_common.schema._TierFeatureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ForbiddenOverride", 
    "name", 
    "overriddenParams", 
    "validateOverrideFields"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._TierFeatureModel._ForbiddenOverride

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._TierFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._TierFeatureModel.validateOverrideFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, oParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._TierFeatureModel"
}

**Additional Topics:** Battle Modes and Scenarios, Security and Validation

### renewable_subscription_common.schema._TierModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "checkUniqFeatures", 
    "features", 
    "id", 
    "productCodes", 
    "productEnabledForSteam"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._TierModel.checkUniqFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, modelsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.schema._TierModel"
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema._checkUniqListItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modelsList, fieldGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### renewable_subscription_common.schema._createBPpointsListField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### renewable_subscription_common.schema._logger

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

### renewable_subscription_common.schema._subscriptionFeaturesSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### renewable_subscription_common.schema._validateStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Security and Validation

### renewable_subscription_common.schema._validateVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation, Vehicles

### renewable_subscription_common.schema.clientFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### renewable_subscription_common.schema.getAllIntergatedGameModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### renewable_subscription_common.schema.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### renewable_subscription_common.schema.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.schema.validateCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (custData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Security and Validation

## Relationships

- renewable_subscription_common.schema._ReserveGainsPerBattle - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._PassiveCrewXPFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._PassiveCrewXPFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._PassiveCrewXPFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._ExcludedMapFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ExcludedMapFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._ExcludedMapFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema.GameParamsScopeFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- renewable_subscription_common.schema.GameParamsScopeFlags - **DECLARES_METHOD** -> renewable_subscription_common.schema.GameParamsScopeFlags._member_type_ (Runtime class dictionary)
- renewable_subscription_common.schema - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- renewable_subscription_common.schema._SubscriptionFullModel - **INHERITS** -> renewable_subscription_common.schema._SubscriptionFeaturesModel (Runtime class __bases__)
- renewable_subscription_common.schema._SubscriptionFullModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._SubscriptionFullModel.getTierSettingsById (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._SubscriptionFullModel._initOverriddenTiers (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._SubscriptionFullModel.getTierProductCodes (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._SubscriptionFullModel.getAllProductCodes (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._SubscriptionFullModel._initTierSubscriptionCodes (Runtime class dictionary)
- renewable_subscription_common.schema._ProBoostFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ProBoostFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._ProBoostFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._ProBoostFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._ProBoostFeatureModel.checkUniqueTankClasses (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFeaturesModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._SubscriptionFeaturesModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._SubscriptionFeaturesModel.getAvailableFeatures (Runtime class dictionary)
- renewable_subscription_common.schema._CustomCompensation - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._BPpointsOverride - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._TierModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._TierModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._TierModel.checkUniqFeatures (Runtime class dictionary)
- renewable_subscription_common.schema - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- renewable_subscription_common.schema._ServiceRecordCustomizationFeature - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ServiceRecordCustomizationFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._ServiceRecordCustomizationFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BattleBonusesFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BattleBonusesFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._BattleBonusesFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._TierFeatureModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._TierFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._TierFeatureModel._ForbiddenOverride (Runtime class dictionary)
- renewable_subscription_common.schema._TierFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._TierFeatureModel.validateOverrideFields (Runtime class dictionary)
- renewable_subscription_common.schema._CompatibleVehicles - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- renewable_subscription_common.schema - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- renewable_subscription_common.schema._OptionalDevicesAssistantFeature - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._OptionalDevicesAssistantFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._OptionalDevicesAssistantFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema - **IMPORTS** -> typing (Runtime module namespace reference)
- renewable_subscription_common.schema - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- renewable_subscription_common.schema._AdditionalXPBonusFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._AdditionalXPBonusFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._AdditionalXPBonusFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BPpoints - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._BPpoints - **DECLARES_METHOD** -> renewable_subscription_common.schema._BPpoints.getPointsForVehicle (Runtime class dictionary)
- renewable_subscription_common.schema._Customization - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._BonusFactors - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._ExclusiveVehicleFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ExclusiveVehicleFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._ExclusiveVehicleFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFeaturesSchema - **INHERITS** -> game_params_common.schema.GameParamsSchema (Runtime class __bases__)
- renewable_subscription_common.schema - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- renewable_subscription_common.schema - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- renewable_subscription_common.schema - **IMPORTS** -> constants (Runtime module namespace reference)
- renewable_subscription_common.schema._CrewAssistantFeature - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._CrewAssistantFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._CrewAssistantFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BadgesFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BadgesFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._BadgesFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema - **IMPORTS** -> logging (Runtime module namespace reference)
- renewable_subscription_common.schema.Features - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.schema._ExclusiveVehicle - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._ExclusiveVehicle - **DECLARES_METHOD** -> renewable_subscription_common.schema._ExclusiveVehicle.getVehicleIntCD (Runtime class dictionary)
- renewable_subscription_common.schema - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.schema._DailyAttendanceFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._DailyAttendanceFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._DailyAttendanceFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._FeatureModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._FeatureModel - **DECLARES_PROPERTY** -> renewable_subscription_common.schema._FeatureModel.available (Runtime property descriptor)
- renewable_subscription_common.schema._FeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._FeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._FeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._FeatureModel.setAvailable (Runtime class dictionary)
- renewable_subscription_common.schema._GoldReserveFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._GoldReserveFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._GoldReserveFeatureModel.getArenaTypeToGain (Runtime class dictionary)
- renewable_subscription_common.schema._GoldReserveFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._GoldReserveFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._GoldReserveFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._GoldReserveFeatureModel.checkUniqArenaBonusTypes (Runtime class dictionary)
- renewable_subscription_common.schema - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- renewable_subscription_common.schema.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- renewable_subscription_common.schema.GameParamsSchema - **DECLARES_METHOD** -> renewable_subscription_common.schema.GameParamsSchema.getModel (Runtime class dictionary)
- renewable_subscription_common.schema.GameParamsSchema - **DECLARES_PROPERTY** -> renewable_subscription_common.schema.GameParamsSchema.gpKey (Runtime property descriptor)
- renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel - **DECLARES_METHOD** -> renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature - **INHERITS** -> renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BattlePassFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._BattlePassFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._BattlePassFeature.checkBPIntegratedModes (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._BattlePassFeature.checkUniqArenaBonusTypes (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._BattlePassFeature.getVehiclePointListsForMode (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature - **DECLARES_METHOD** -> renewable_subscription_common.schema._BattlePassFeature._getArenaBonusTypeIdByName (Runtime class dictionary)