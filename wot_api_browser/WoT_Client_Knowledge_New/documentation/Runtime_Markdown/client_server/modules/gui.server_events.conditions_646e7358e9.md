# gui.server_events.conditions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.conditions
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:12

## Objects

### gui.server_events.conditions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/conditions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 121, 
  "attribute_names": [
    "ABCMeta", 
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "AccountDossierValue", 
    "Achievements", 
    "AndGroup", 
    "BattleBonusType", 
    "BattleCamouflage", 
    "BattleClanMembership", 
    "BattleMap", 
    "BattleResults", 
    "BattleSquad", 
    "BattlesCount", 
    "CLASS_TYPE", 
    "CONST_CONTAINER", 
    "ClanKills", 
    "CorrespondedCamouflage", 
    "CritCondition", 
    "CritsGroup", 
    "Cumulativable", 
    "CumulativeResult", 
    "CumulativeSum", 
    "Customization", 
    "DailyXPFactor", 
    "FirstBlood", 
    "GROUP_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "GlobalRating", 
    "IEventsCache", 
    "IGR", 
    "IIGRController", 
    "IItemsCache", 
    "IWotPlusController", 
    "InClan", 
    "InstalledItemCondition", 
    "InstalledModulesOnVehicle", 
    "LOG_WARNING", 
    "MultiStunEvent", 
    "OrGroup", 
    "PremiumAccount", 
    "PremiumPlusAccount", 
    "PremiumVehicle", 
    "QUESTS", 
    "R", 
    "REQ_CRITERIA", 
    "RESEARCH_CRITERIA", 
    "SoftException", 
    "StaticMapsTrainingWin", 
    "Survive", 
    "Token", 
    "TokenQuestToken", 
    "UnitResults", 
    "VehicleBlockedByArmor", 
    "VehicleDamage", 
    "VehicleDamageCumulative", 
    "VehicleDescr", 
    "VehicleKills", 
    "VehicleKillsCumulative", 
    "VehicleStun", 
    "VehicleStunCumulative", 
    "VehiclesOwned", 
    "VehiclesUnlocked", 
    "Win", 
    "WotPlus", 
    "XPMultipliedVehicle", 
    "_ALL_RELATIONS", 
    "_AVAILABLE_BONUS_TYPES_LABELS", 
    "_AVAILABLE_GUI_TYPES_LABELS", 
    "_AvailabilityCheckable", 
    "_Condition", 
    "_ConditionsGroup", 
    "_CountOrTotalEventsCondition", 
    "_DossierValue", 
    "_ET", 
    "_Negatable", 
    "_RELATIONS", 
    "_RELATIONS_HANDLERS", 
    "_RELATIONS_SCHEME", 
    "_Requirement", 
    "_SORT_ORDER", 
    "_SORT_ORDER_INDICES", 
    "_TOKEN_REQUIREMENT_QUESTS", 
    "_Typeable", 
    "_Updatable", 
    "_VehicleRequirement", 
    "_VehsListCondition", 
    "_VehsListParser", 
    "_VehsListRequirement", 
    "_findRelation", 
    "_getArenaBonusType", 
    "_getArenaBonusTypeForUnit", 
    "_getCustomDescriptionValueFromConditionData", 
    "_getCustomTitleValueFromConditionData", 
    "_getNodeValue", 
    "_getRelationValueFromConditionData", 
    "_handleRelation", 
    "_logger", 
    "_prepareVehData", 
    "abstractmethod", 
    "abstractproperty", 
    "backport", 
    "collectModeNameKwargsByBonusType", 
    "constants", 
    "dependency", 
    "events_constants", 
    "formatters", 
    "getLocalizedData", 
    "getProgressFromQuestWithSingleAccumulative", 
    "getUniqueBonusTypes", 
    "i18n", 
    "logging", 
    "operator", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.conditions.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.AndGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._ConditionsGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.AndGroup._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.AndGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleCamouflage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Vehicle Customization, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.server_events.conditions.BattleCamouflage.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleCamouflage"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.server_events.conditions.BattleCamouflage.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleCamouflage"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.server_events.conditions.BattleClanMembership

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getArenaBonusType", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.server_events.conditions.BattleClanMembership.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleClanMembership"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.server_events.conditions.BattleClanMembership.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleClanMembership"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.server_events.conditions.BattleClanMembership.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleClanMembership"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.server_events.conditions.BattleResults

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "TOP_RANGE_HIGHEST", 
    "TOP_RANGE_LOWEST", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "compareWithMaxHealth", 
    "getAggregatedKeys", 
    "getMaxRange", 
    "getTopRange", 
    "isAvg", 
    "isNegative", 
    "isTotal", 
    "keyName", 
    "localeKey", 
    "negate", 
    "relation", 
    "relationValue", 
    "update"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable", 
    "gui.server_events.conditions._Updatable"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.compareWithMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.server_events.conditions.BattleResults.getAggregatedKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.getMaxRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.getTopRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.isAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.isTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.localeKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.relation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.relationValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleResults.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, groupType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleSquad

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleSquad.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleSquad"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattleSquad.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattleSquad"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattlesCount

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
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString", 
    "hasUpperLimit"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattlesCount.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattlesCount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattlesCount.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattlesCount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattlesCount.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattlesCount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattlesCount.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattlesCount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.BattlesCount.hasUpperLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.BattlesCount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CLASS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CONDITION", 
    "CONDITION_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.ClanKills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getCamos2ids", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.ClanKills.getCamos2ids

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.ClanKills"
}

**Additional Topics:** Clans and Team Play, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.server_events.conditions.ClanKills.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.ClanKills"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.ClanKills.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.ClanKills"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition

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
    "getCritName", 
    "getCritType", 
    "isNegative", 
    "negate", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition.getCritName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CritCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition.getCritType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CritCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CritCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CritCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition.relation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.CritCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CritCondition.relationValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.CritCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CumulativeResult__getLabelString", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString", 
    "keyName"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult._CumulativeResult__getLabelString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeResult.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeSum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeSum.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeSum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeSum.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeSum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.CumulativeSum.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.CumulativeSum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.FirstBlood

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.FirstBlood.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.FirstBlood"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.FirstBlood.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.FirstBlood"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.GROUP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AND", 
    "OR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.GlobalRating

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "negate", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.GlobalRating._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.GlobalRating"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.GlobalRating.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.GlobalRating"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.GlobalRating.relation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.GlobalRating"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.GlobalRating.relationValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.GlobalRating"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.conditions.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IIGRController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.IIGRController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InClan

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getClanIds", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InClan._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InClan"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InClan.getClanIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InClan"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InClan.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InClan"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InClan.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InClan"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InstalledItemCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getItemType", 
    "getItemsList", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InstalledItemCondition._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InstalledItemCondition.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InstalledItemCondition.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InstalledItemCondition.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.InstalledItemCondition.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.conditions.MultiStunEvent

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
    "isNegative", 
    "negate", 
    "relation", 
    "relationValue", 
    "stunnedByShot"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.MultiStunEvent.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.MultiStunEvent.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.MultiStunEvent.relation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.MultiStunEvent.relationValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.MultiStunEvent.stunnedByShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.OrGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._ConditionsGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.OrGroup._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.OrGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.PremiumAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isPremiumNeeded", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumAccount._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumAccount"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumAccount.isPremiumNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumAccount"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumAccount.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumAccount"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumPlusAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isPremiumNeeded", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumPlusAccount._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumPlusAccount"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumPlusAccount.isPremiumNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumPlusAccount"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumPlusAccount.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumPlusAccount"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getFilterCriteria", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumVehicle._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumVehicle.getFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.PremiumVehicle.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.PremiumVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.conditions.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.RESEARCH_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "VEHICLE_TO_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.conditions.RESEARCH_CRITERIA.VEHICLE_TO_UNLOCK

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.RESEARCH_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.conditions.StaticMapsTrainingWin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getCustomDescription"
  ], 
  "bases": [
    "gui.server_events.conditions.Win"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.StaticMapsTrainingWin.getCustomDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.StaticMapsTrainingWin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Survive

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Survive.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Survive"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Survive.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Survive"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "eventsCache", 
    "getConsumeCount", 
    "getID", 
    "getImage", 
    "getNeededCount", 
    "getReceivedCount", 
    "getStyleID", 
    "getUserName", 
    "getWebID", 
    "isConsumable", 
    "isDailyQuest", 
    "isDisplayable", 
    "isOnSale", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getConsumeCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getNeededCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getReceivedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.getWebID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.isConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.isDailyQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.Token.isDisplayable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.isOnSale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.Token.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.TokenQuestToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions.Token"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.TokenQuestToken._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.TokenQuestToken"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.UnitResults

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getResults", 
    "getUnitKey", 
    "getUnitVehDamage", 
    "getUnitVehKills", 
    "isAllAlive", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.UnitResults.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.UnitResults"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.UnitResults.getUnitKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.UnitResults"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.UnitResults.getUnitVehDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.UnitResults"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.UnitResults.getUnitVehKills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.UnitResults"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.UnitResults.isAllAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.UnitResults"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.UnitResults.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.UnitResults"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleBlockedByArmor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData"
  ], 
  "bases": [
    "gui.server_events.conditions._CountOrTotalEventsCondition"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleBlockedByArmor.getLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleBlockedByArmor"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleBlockedByArmor.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleBlockedByArmor"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleDamage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "SPECIAL_LABELS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData"
  ], 
  "bases": [
    "gui.server_events.conditions._CountOrTotalEventsCondition"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleDamage.getLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleDamage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleDamage.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleDamage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.VehicleKills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "SPECIAL_LABELS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKills.getLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKills"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKills.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKills"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKills.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKills"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKillsCumulative

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions.VehicleKills", 
    "gui.server_events.conditions.Cumulativable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKillsCumulative.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKillsCumulative.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKillsCumulative.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleKillsCumulative.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleStunCumulative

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
    "getBonusData", 
    "getKey", 
    "getLabelKey", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions.VehicleStun", 
    "gui.server_events.conditions.Cumulativable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleStunCumulative.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleStunCumulative.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleStunCumulative.getLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleStunCumulative.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehicleStunCumulative.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehiclesUnlocked

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkVehicle", 
    "_getDefaultCriteria"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListRequirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehiclesUnlocked._checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehiclesUnlocked"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.VehiclesUnlocked._getDefaultCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.VehiclesUnlocked"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.WotPlus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isWotPlusNeeded", 
    "negate", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.WotPlus._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.WotPlus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.WotPlus.isWotPlusNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.WotPlus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.WotPlus.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.WotPlus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.XPMultipliedVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getValue", 
    "isAvailableReason", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.XPMultipliedVehicle._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.XPMultipliedVehicle.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.XPMultipliedVehicle.isAvailableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions.XPMultipliedVehicle.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._ConditionsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addNewCondition", 
    "_sortItems", 
    "add", 
    "classType", 
    "find", 
    "findAll", 
    "getName", 
    "getSortedItems", 
    "isAvailable", 
    "isEmpty", 
    "isHidden", 
    "negate", 
    "remove"
  ], 
  "bases": [
    "gui.server_events.conditions._AvailabilityCheckable", 
    "gui.server_events.conditions._Negatable", 
    "gui.server_events.conditions._Typeable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup._addNewCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cond)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.classType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.findAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.getSortedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ConditionsGroup.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._CountOrTotalEventsCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isEventCount"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue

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
    "_checkDossier", 
    "average", 
    "negate", 
    "recordName", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue._checkDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._DossierValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue.average

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._DossierValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue.recordName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue.relation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._DossierValue.relationValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._ET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._RELATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EQ", 
    "GT", 
    "GTQ", 
    "LS", 
    "LSQ", 
    "NEQ", 
    "_OPPOSITE", 
    "getOppositeRelation"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._RELATIONS.getOppositeRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, relation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._RELATIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._RELATIONS_SCHEME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALTERNATIVE", 
    "DEFAULT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._Typeable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "classType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._Typeable.classType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._Typeable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._Updatable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._Updatable.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, groupType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._Updatable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehicleRequirement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehicleRequirement._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehicleRequirement"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clearItemsCache", 
    "data", 
    "getAttackReason", 
    "getAttackReasonIdx", 
    "getBeyondVisionRadius", 
    "getClassesDiversity", 
    "getDamageDealt", 
    "getDirectHitsReceived", 
    "getDistance", 
    "getEnemyIsNotSpotted", 
    "getFireStarted", 
    "getLabelKey", 
    "getSpotEnemy", 
    "getTimeLimit", 
    "getVehiclesData", 
    "getVehiclesList", 
    "getWhileFullHealth", 
    "getWhileInvisible", 
    "getWhileMovingAtSpeed", 
    "getwhileEnemyInvisible", 
    "isNegative", 
    "negate", 
    "parseFilters", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._VehsListParser"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.clearItemsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getAttackReasonIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getBeyondVisionRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getClassesDiversity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getDirectHitsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getEnemyIsNotSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getFireStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getLabelKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getSpotEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getTimeLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListCondition.getVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListCondition.getWhileFullHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getWhileInvisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.getWhileMovingAtSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### gui.server_events.conditions._VehsListCondition.getwhileEnemyInvisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.isNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.parseFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.relation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListCondition.relationValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_clearItemsCache", 
    "_getDefaultCriteria", 
    "_getVehiclesCache", 
    "_getVehiclesList", 
    "_isAnyVehicleAcceptable", 
    "_parseFilters", 
    "_postProcessCriteria", 
    "getFilterCriteria", 
    "isAnyVehicleAcceptable", 
    "itemsCache", 
    "parseClasses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListParser._clearItemsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListParser._getDefaultCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListParser._getVehiclesCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListParser._getVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListParser._isAnyVehicleAcceptable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListParser._parseFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListParser._postProcessCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultCriteria, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.conditions._VehsListParser.getFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListParser.isAnyVehicleAcceptable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListParser.parseClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListRequirement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkVehicle", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListCondition", 
    "gui.server_events.conditions._AvailabilityCheckable", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._VehsListRequirement._checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListRequirement"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.conditions._VehsListRequirement._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.conditions._VehsListRequirement"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._findRelation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (condDataKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._getArenaBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preBattleCond)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._getCustomDescriptionValueFromConditionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._getCustomTitleValueFromConditionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._getNodeValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, XML and Game Configuration

### gui.server_events.conditions._getRelationValueFromConditionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions._handleRelation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (relation, source, toCompare)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.conditions._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.conditions._prepareVehData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.abstractproperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.collectModeNameKwargsByBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.getLocalizedData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.conditions.getProgressFromQuestWithSingleAccumulative

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.conditions.getUniqueBonusTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.conditions.WotPlus - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.WotPlus - **DECLARES_METHOD** -> gui.server_events.conditions.WotPlus.isWotPlusNeeded (Runtime class dictionary)
- gui.server_events.conditions.WotPlus - **DECLARES_METHOD** -> gui.server_events.conditions.WotPlus.negate (Runtime class dictionary)
- gui.server_events.conditions.WotPlus - **DECLARES_METHOD** -> gui.server_events.conditions.WotPlus._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative - **INHERITS** -> gui.server_events.conditions.VehicleKills (Runtime class __bases__)
- gui.server_events.conditions.VehicleKillsCumulative - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.VehicleKillsCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKillsCumulative.getUserString (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKillsCumulative.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKillsCumulative.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKillsCumulative.getKey (Runtime class dictionary)
- gui.server_events.conditions.MultiStunEvent - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.MultiStunEvent - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.MultiStunEvent - **DECLARES_METHOD** -> gui.server_events.conditions.MultiStunEvent.isNegative (Runtime class dictionary)
- gui.server_events.conditions.MultiStunEvent - **DECLARES_PROPERTY** -> gui.server_events.conditions.MultiStunEvent.stunnedByShot (Runtime property descriptor)
- gui.server_events.conditions.MultiStunEvent - **DECLARES_PROPERTY** -> gui.server_events.conditions.MultiStunEvent.relationValue (Runtime property descriptor)
- gui.server_events.conditions.MultiStunEvent - **DECLARES_PROPERTY** -> gui.server_events.conditions.MultiStunEvent.relation (Runtime property descriptor)
- gui.server_events.conditions.MultiStunEvent - **DECLARES_METHOD** -> gui.server_events.conditions.MultiStunEvent.negate (Runtime class dictionary)
- gui.server_events.conditions._RELATIONS_SCHEME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions.StaticMapsTrainingWin - **INHERITS** -> gui.server_events.conditions.Win (Runtime class __bases__)
- gui.server_events.conditions.StaticMapsTrainingWin - **DECLARES_METHOD** -> gui.server_events.conditions.StaticMapsTrainingWin.getCustomDescription (Runtime class dictionary)
- gui.server_events.conditions.BattleSquad - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleSquad - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleSquad - **DECLARES_METHOD** -> gui.server_events.conditions.BattleSquad.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleSquad - **DECLARES_METHOD** -> gui.server_events.conditions.BattleSquad.getValue (Runtime class dictionary)
- gui.server_events.conditions.VehiclesUnlocked - **INHERITS** -> gui.server_events.conditions._VehsListRequirement (Runtime class __bases__)
- gui.server_events.conditions.VehiclesUnlocked - **DECLARES_METHOD** -> gui.server_events.conditions.VehiclesUnlocked._getDefaultCriteria (Runtime class dictionary)
- gui.server_events.conditions.VehiclesUnlocked - **DECLARES_METHOD** -> gui.server_events.conditions.VehiclesUnlocked._checkVehicle (Runtime class dictionary)
- gui.server_events.conditions._Updatable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._Updatable - **DECLARES_METHOD** -> gui.server_events.conditions._Updatable.update (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.server_events.conditions.Survive - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Survive - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.Survive - **DECLARES_METHOD** -> gui.server_events.conditions.Survive.negate (Runtime class dictionary)
- gui.server_events.conditions.Survive - **DECLARES_METHOD** -> gui.server_events.conditions.Survive.getValue (Runtime class dictionary)
- gui.server_events.conditions.OrGroup - **INHERITS** -> gui.server_events.conditions._ConditionsGroup (Runtime class __bases__)
- gui.server_events.conditions.OrGroup - **DECLARES_METHOD** -> gui.server_events.conditions.OrGroup._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.FirstBlood - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.FirstBlood - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.FirstBlood - **DECLARES_METHOD** -> gui.server_events.conditions.FirstBlood.negate (Runtime class dictionary)
- gui.server_events.conditions.FirstBlood - **DECLARES_METHOD** -> gui.server_events.conditions.FirstBlood.getValue (Runtime class dictionary)
- gui.server_events.conditions._VehicleRequirement - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions._VehicleRequirement - **DECLARES_METHOD** -> gui.server_events.conditions._VehicleRequirement._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.CritCondition - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.CritCondition - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.CritCondition - **DECLARES_METHOD** -> gui.server_events.conditions.CritCondition.getCritName (Runtime class dictionary)
- gui.server_events.conditions.CritCondition - **DECLARES_METHOD** -> gui.server_events.conditions.CritCondition.isNegative (Runtime class dictionary)
- gui.server_events.conditions.CritCondition - **DECLARES_PROPERTY** -> gui.server_events.conditions.CritCondition.relationValue (Runtime property descriptor)
- gui.server_events.conditions.CritCondition - **DECLARES_PROPERTY** -> gui.server_events.conditions.CritCondition.relation (Runtime property descriptor)
- gui.server_events.conditions.CritCondition - **DECLARES_METHOD** -> gui.server_events.conditions.CritCondition.negate (Runtime class dictionary)
- gui.server_events.conditions.CritCondition - **DECLARES_METHOD** -> gui.server_events.conditions.CritCondition.getCritType (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.start (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.init (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.update (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.conditions.VehicleKills - **INHERITS** -> gui.server_events.conditions._VehsListCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleKills - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKills.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions.VehicleKills - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKills.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleKills - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleKills.negate (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative - **INHERITS** -> gui.server_events.conditions.VehicleStun (Runtime class __bases__)
- gui.server_events.conditions.VehicleStunCumulative - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.VehicleStunCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStunCumulative.getUserString (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStunCumulative.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStunCumulative.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStunCumulative.getKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStunCumulative.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- gui.server_events.conditions.ABCMeta - **DECLARES_METHOD** -> gui.server_events.conditions.ABCMeta._dump_registry (Runtime class dictionary)
- gui.server_events.conditions.ABCMeta - **DECLARES_METHOD** -> gui.server_events.conditions.ABCMeta.register (Runtime class dictionary)
- gui.server_events.conditions.TokenQuestToken - **INHERITS** -> gui.server_events.conditions.Token (Runtime class __bases__)
- gui.server_events.conditions.TokenQuestToken - **DECLARES_METHOD** -> gui.server_events.conditions.TokenQuestToken._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.InClan - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.InClan - **DECLARES_METHOD** -> gui.server_events.conditions.InClan.isNegative (Runtime class dictionary)
- gui.server_events.conditions.InClan - **DECLARES_METHOD** -> gui.server_events.conditions.InClan.negate (Runtime class dictionary)
- gui.server_events.conditions.InClan - **DECLARES_METHOD** -> gui.server_events.conditions.InClan.getClanIds (Runtime class dictionary)
- gui.server_events.conditions.InClan - **DECLARES_METHOD** -> gui.server_events.conditions.InClan._isAvailable (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.conditions.BattleClanMembership - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleClanMembership - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleClanMembership - **DECLARES_METHOD** -> gui.server_events.conditions.BattleClanMembership.getArenaBonusType (Runtime class dictionary)
- gui.server_events.conditions.BattleClanMembership - **DECLARES_METHOD** -> gui.server_events.conditions.BattleClanMembership.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleClanMembership - **DECLARES_METHOD** -> gui.server_events.conditions.BattleClanMembership.getValue (Runtime class dictionary)
- gui.server_events.conditions.GROUP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.conditions._Typeable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._Typeable - **DECLARES_PROPERTY** -> gui.server_events.conditions._Typeable.classType (Runtime property descriptor)
- gui.server_events.conditions.Token - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getNeededCount (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getStyleID (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getConsumeCount (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getID (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.isDisplayable (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getWebID (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.isOnSale (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.negate (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getUserName (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getReceivedCount (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.isDailyQuest (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.isConsumable (Runtime class dictionary)
- gui.server_events.conditions.Token - **DECLARES_METHOD** -> gui.server_events.conditions.Token.getImage (Runtime class dictionary)
- gui.server_events.conditions.RESEARCH_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.RESEARCH_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.RESEARCH_CRITERIA.VEHICLE_TO_UNLOCK (Runtime class dictionary)
- gui.server_events.conditions.ClanKills - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.ClanKills - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.ClanKills - **DECLARES_METHOD** -> gui.server_events.conditions.ClanKills.getCamos2ids (Runtime class dictionary)
- gui.server_events.conditions.ClanKills - **DECLARES_METHOD** -> gui.server_events.conditions.ClanKills.negate (Runtime class dictionary)
- gui.server_events.conditions.ClanKills - **DECLARES_METHOD** -> gui.server_events.conditions.ClanKills.isNegative (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.server_events.conditions.VehicleBlockedByArmor - **INHERITS** -> gui.server_events.conditions._CountOrTotalEventsCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleBlockedByArmor - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleBlockedByArmor.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleBlockedByArmor - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleBlockedByArmor.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._getDefaultCriteria (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._postProcessCriteria (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser.isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._getVehiclesCache (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser.parseClasses (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser.getFilterCriteria (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._parseFilters (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListParser._getVehiclesList (Runtime class dictionary)
- gui.server_events.conditions.CLASS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions.PremiumVehicle - **INHERITS** -> gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.PremiumVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumVehicle.getFilterCriteria (Runtime class dictionary)
- gui.server_events.conditions.PremiumVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumVehicle.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumVehicle._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.CumulativeSum - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.CumulativeSum - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeSum.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.CumulativeSum - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeSum.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.CumulativeSum - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeSum.getKey (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.BattlesCount - **DECLARES_METHOD** -> gui.server_events.conditions.BattlesCount.hasUpperLimit (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount - **DECLARES_METHOD** -> gui.server_events.conditions.BattlesCount.getUserString (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount - **DECLARES_METHOD** -> gui.server_events.conditions.BattlesCount.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount - **DECLARES_METHOD** -> gui.server_events.conditions.BattlesCount.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount - **DECLARES_METHOD** -> gui.server_events.conditions.BattlesCount.getKey (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeResult.getUserString (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeResult.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeResult.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult - **DECLARES_PROPERTY** -> gui.server_events.conditions.CumulativeResult.keyName (Runtime property descriptor)
- gui.server_events.conditions.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeResult.getKey (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.conditions.CumulativeResult._CumulativeResult__getLabelString (Runtime class dictionary)
- gui.server_events.conditions.AndGroup - **INHERITS** -> gui.server_events.conditions._ConditionsGroup (Runtime class __bases__)
- gui.server_events.conditions.AndGroup - **DECLARES_METHOD** -> gui.server_events.conditions.AndGroup._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.conditions.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.server_events.conditions.UnitResults - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.UnitResults - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.UnitResults - **DECLARES_METHOD** -> gui.server_events.conditions.UnitResults.getUnitVehKills (Runtime class dictionary)
- gui.server_events.conditions.UnitResults - **DECLARES_METHOD** -> gui.server_events.conditions.UnitResults.getResults (Runtime class dictionary)
- gui.server_events.conditions.UnitResults - **DECLARES_METHOD** -> gui.server_events.conditions.UnitResults.isAllAlive (Runtime class dictionary)
- gui.server_events.conditions.UnitResults - **DECLARES_METHOD** -> gui.server_events.conditions.UnitResults.negate (Runtime class dictionary)
- gui.server_events.conditions.UnitResults - **DECLARES_METHOD** -> gui.server_events.conditions.UnitResults.getUnitKey (Runtime class dictionary)
- gui.server_events.conditions.UnitResults - **DECLARES_METHOD** -> gui.server_events.conditions.UnitResults.getUnitVehDamage (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions._VehsListCondition - **INHERITS** -> gui.server_events.conditions._VehsListParser (Runtime class __bases__)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getFireStarted (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getAttackReasonIdx (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getDistance (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getWhileInvisible (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getClassesDiversity (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_PROPERTY** -> gui.server_events.conditions._VehsListCondition.relationValue (Runtime property descriptor)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getAttackReason (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_PROPERTY** -> gui.server_events.conditions._VehsListCondition.relation (Runtime property descriptor)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getWhileMovingAtSpeed (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.negate (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getVehiclesList (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_PROPERTY** -> gui.server_events.conditions._VehsListCondition.data (Runtime property descriptor)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getEnemyIsNotSpotted (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getBeyondVisionRadius (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getwhileEnemyInvisible (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.isNegative (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getTimeLimit (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getDirectHitsReceived (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getWhileFullHealth (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getSpotEnemy (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.parseFilters (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListCondition.getDamageDealt (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleResults - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleResults - **INHERITS** -> gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.update (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_PROPERTY** -> gui.server_events.conditions.BattleResults.relationValue (Runtime property descriptor)
- gui.server_events.conditions.BattleResults - **DECLARES_PROPERTY** -> gui.server_events.conditions.BattleResults.keyName (Runtime property descriptor)
- gui.server_events.conditions.BattleResults - **DECLARES_PROPERTY** -> gui.server_events.conditions.BattleResults.relation (Runtime property descriptor)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.getTopRange (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.getMaxRange (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_PROPERTY** -> gui.server_events.conditions.BattleResults.localeKey (Runtime property descriptor)
- gui.server_events.conditions.BattleResults - **DECLARES_PROPERTY** -> gui.server_events.conditions.BattleResults.compareWithMaxHealth (Runtime property descriptor)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.isNegative (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.getAggregatedKeys (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.isTotal (Runtime class dictionary)
- gui.server_events.conditions.BattleResults - **DECLARES_METHOD** -> gui.server_events.conditions.BattleResults.isAvg (Runtime class dictionary)
- gui.server_events.conditions.GlobalRating - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.GlobalRating - **DECLARES_PROPERTY** -> gui.server_events.conditions.GlobalRating.relation (Runtime property descriptor)
- gui.server_events.conditions.GlobalRating - **DECLARES_METHOD** -> gui.server_events.conditions.GlobalRating.negate (Runtime class dictionary)
- gui.server_events.conditions.GlobalRating - **DECLARES_METHOD** -> gui.server_events.conditions.GlobalRating._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.GlobalRating - **DECLARES_PROPERTY** -> gui.server_events.conditions.GlobalRating.relationValue (Runtime property descriptor)
- gui.server_events.conditions._VehsListRequirement - **INHERITS** -> gui.server_events.conditions._VehsListCondition (Runtime class __bases__)
- gui.server_events.conditions._VehsListRequirement - **INHERITS** -> gui.server_events.conditions._AvailabilityCheckable (Runtime class __bases__)
- gui.server_events.conditions._VehsListRequirement - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions._VehsListRequirement - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListRequirement._checkVehicle (Runtime class dictionary)
- gui.server_events.conditions._VehsListRequirement - **DECLARES_METHOD** -> gui.server_events.conditions._VehsListRequirement._isAvailable (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **INHERITS** -> gui.server_events.conditions._AvailabilityCheckable (Runtime class __bases__)
- gui.server_events.conditions._ConditionsGroup - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions._ConditionsGroup - **INHERITS** -> gui.server_events.conditions._Typeable (Runtime class __bases__)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_PROPERTY** -> gui.server_events.conditions._ConditionsGroup.classType (Runtime property descriptor)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup._sortItems (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.getSortedItems (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup._addNewCondition (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.negate (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.find (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.getName (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.remove (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.add (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.isEmpty (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.isAvailable (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.isHidden (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup - **DECLARES_METHOD** -> gui.server_events.conditions._ConditionsGroup.findAll (Runtime class dictionary)
- gui.server_events.conditions.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.conditions.IIGRController - **DECLARES_METHOD** -> gui.server_events.conditions.IIGRController.getXPFactor (Runtime class dictionary)
- gui.server_events.conditions.IIGRController - **DECLARES_METHOD** -> gui.server_events.conditions.IIGRController.getRoomType (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle - **INHERITS** -> gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.XPMultipliedVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.XPMultipliedVehicle.isAvailableReason (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.XPMultipliedVehicle._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.XPMultipliedVehicle.getValue (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.XPMultipliedVehicle.negate (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.conditions.VehicleDamage - **INHERITS** -> gui.server_events.conditions._CountOrTotalEventsCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleDamage - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDamage.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamage - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDamage.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions._DossierValue - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions._DossierValue - **DECLARES_PROPERTY** -> gui.server_events.conditions._DossierValue.recordName (Runtime property descriptor)
- gui.server_events.conditions._DossierValue - **DECLARES_PROPERTY** -> gui.server_events.conditions._DossierValue.average (Runtime property descriptor)
- gui.server_events.conditions._DossierValue - **DECLARES_METHOD** -> gui.server_events.conditions._DossierValue._checkDossier (Runtime class dictionary)
- gui.server_events.conditions._DossierValue - **DECLARES_PROPERTY** -> gui.server_events.conditions._DossierValue.relationValue (Runtime property descriptor)
- gui.server_events.conditions._DossierValue - **DECLARES_PROPERTY** -> gui.server_events.conditions._DossierValue.relation (Runtime property descriptor)
- gui.server_events.conditions._DossierValue - **DECLARES_METHOD** -> gui.server_events.conditions._DossierValue.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumAccount - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.PremiumAccount - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumAccount.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumAccount - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumAccount._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.PremiumAccount - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumAccount.isPremiumNeeded (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition - **INHERITS** -> gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.InstalledItemCondition - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledItemCondition.getItemsList (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledItemCondition.isNegative (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledItemCondition._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledItemCondition.getItemType (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledItemCondition.negate (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> gui.server_events.events_constants (Runtime module namespace reference)
- gui.server_events.conditions.PremiumPlusAccount - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.PremiumPlusAccount - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumPlusAccount.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumPlusAccount - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumPlusAccount._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.PremiumPlusAccount - **DECLARES_METHOD** -> gui.server_events.conditions.PremiumPlusAccount.isPremiumNeeded (Runtime class dictionary)
- gui.server_events.conditions.BattleCamouflage - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleCamouflage - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleCamouflage - **DECLARES_METHOD** -> gui.server_events.conditions.BattleCamouflage.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleCamouflage - **DECLARES_METHOD** -> gui.server_events.conditions.BattleCamouflage.getValue (Runtime class dictionary)
- gui.server_events.conditions._RELATIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions._RELATIONS - **DECLARES_METHOD** -> gui.server_events.conditions._RELATIONS.getOppositeRelation (Runtime class dictionary)
- gui.server_events.conditions.abstractproperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.server_events.conditions._CountOrTotalEventsCondition - **INHERITS** -> gui.server_events.conditions._VehsListCondition (Runtime class __bases__)
- gui.server_events.conditions._CountOrTotalEventsCondition - **DECLARES_METHOD** -> gui.server_events.conditions._CountOrTotalEventsCondition.isEventCount (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.server_events.conditions._Negatable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._Negatable - **DECLARES_METHOD** -> gui.server_events.conditions._Negatable.negate (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr - **INHERITS** -> gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.VehicleDescr - **INHERITS** -> gui.server_events.conditions._VehsListParser (Runtime class __bases__)
- gui.server_events.conditions.VehicleDescr - **INHERITS** -> gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.VehicleDescr - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDescr.getVehiclesList (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDescr.clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDescr._postProcessCriteria (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDescr._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDescr.update (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDescr.negate (Runtime class dictionary)
- gui.server_events.conditions._AvailabilityCheckable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._AvailabilityCheckable - **DECLARES_METHOD** -> gui.server_events.conditions._AvailabilityCheckable.isAvailable (Runtime class dictionary)
- gui.server_events.conditions._AvailabilityCheckable - **DECLARES_METHOD** -> gui.server_events.conditions._AvailabilityCheckable._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.Achievements - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Achievements - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.Achievements - **INHERITS** -> gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.Achievements - **DECLARES_METHOD** -> gui.server_events.conditions.Achievements.isNegative (Runtime class dictionary)
- gui.server_events.conditions.Achievements - **DECLARES_METHOD** -> gui.server_events.conditions.Achievements.update (Runtime class dictionary)
- gui.server_events.conditions.Achievements - **DECLARES_METHOD** -> gui.server_events.conditions.Achievements.getValue (Runtime class dictionary)
- gui.server_events.conditions.Achievements - **DECLARES_METHOD** -> gui.server_events.conditions.Achievements.negate (Runtime class dictionary)
- gui.server_events.conditions.VehicleStun - **INHERITS** -> gui.server_events.conditions._CountOrTotalEventsCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleStun - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStun.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleStun - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleStun.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions.BattleBonusType - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleBonusType - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleBonusType - **DECLARES_METHOD** -> gui.server_events.conditions.BattleBonusType.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleBonusType - **DECLARES_METHOD** -> gui.server_events.conditions.BattleBonusType.getValue (Runtime class dictionary)
- gui.server_events.conditions.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.QUESTS - **DECLARES_METHOD** -> gui.server_events.conditions.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.conditions.QUESTS - **DECLARES_METHOD** -> gui.server_events.conditions.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.conditions.QUESTS - **DECLARES_METHOD** -> gui.server_events.conditions.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.conditions.QUESTS - **DECLARES_METHOD** -> gui.server_events.conditions.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.conditions.QUESTS - **DECLARES_METHOD** -> gui.server_events.conditions.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.conditions.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.conditions.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.conditions.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.conditions.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.conditions.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.conditions.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.conditions.InstalledModulesOnVehicle - **INHERITS** -> gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.InstalledModulesOnVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledModulesOnVehicle._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.InstalledModulesOnVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledModulesOnVehicle.getModulesConditions (Runtime class dictionary)
- gui.server_events.conditions.InstalledModulesOnVehicle - **DECLARES_METHOD** -> gui.server_events.conditions.InstalledModulesOnVehicle.negate (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.conditions.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.conditions.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IItemsCache.items (Runtime property descriptor)
- gui.server_events.conditions.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.conditions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.conditions.IItemsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IItemsCache.update (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IItemsCache.init (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache - **DECLARES_METHOD** -> gui.server_events.conditions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.conditions.AccountDossierValue - **INHERITS** -> gui.server_events.conditions._DossierValue (Runtime class __bases__)
- gui.server_events.conditions.AccountDossierValue - **DECLARES_METHOD** -> gui.server_events.conditions.AccountDossierValue._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.VehiclesOwned - **INHERITS** -> gui.server_events.conditions._VehsListRequirement (Runtime class __bases__)
- gui.server_events.conditions.VehiclesOwned - **DECLARES_METHOD** -> gui.server_events.conditions.VehiclesOwned._checkVehicle (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative - **INHERITS** -> gui.server_events.conditions.VehicleDamage (Runtime class __bases__)
- gui.server_events.conditions.VehicleDamageCumulative - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.VehicleDamageCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDamageCumulative.getUserString (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDamageCumulative.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDamageCumulative.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative - **DECLARES_METHOD** -> gui.server_events.conditions.VehicleDamageCumulative.getKey (Runtime class dictionary)
- gui.server_events.conditions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.server_events.conditions._Requirement - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions._Requirement - **INHERITS** -> gui.server_events.conditions._AvailabilityCheckable (Runtime class __bases__)
- gui.server_events.conditions._Requirement - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.IGR - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.IGR - **INHERITS** -> gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.IGR - **DECLARES_METHOD** -> gui.server_events.conditions.IGR.getIgrTypes (Runtime class dictionary)
- gui.server_events.conditions.IGR - **DECLARES_METHOD** -> gui.server_events.conditions.IGR._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.IGR - **DECLARES_METHOD** -> gui.server_events.conditions.IGR.update (Runtime class dictionary)
- gui.server_events.conditions.IGR - **DECLARES_METHOD** -> gui.server_events.conditions.IGR.negate (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.server_events.conditions.CorrespondedCamouflage - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.CorrespondedCamouflage - **DECLARES_METHOD** -> gui.server_events.conditions.CorrespondedCamouflage.negate (Runtime class dictionary)
- gui.server_events.conditions.CorrespondedCamouflage - **DECLARES_METHOD** -> gui.server_events.conditions.CorrespondedCamouflage.getValue (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getState (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getTier (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController - **DECLARES_METHOD** -> gui.server_events.conditions.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.server_events.conditions.Win - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Win - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.Win - **DECLARES_METHOD** -> gui.server_events.conditions.Win.negate (Runtime class dictionary)
- gui.server_events.conditions.Win - **DECLARES_METHOD** -> gui.server_events.conditions.Win.getValue (Runtime class dictionary)
- gui.server_events.conditions.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.ATTACK_REASON - **DECLARES_METHOD** -> gui.server_events.conditions.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.server_events.conditions.ATTACK_REASON - **DECLARES_METHOD** -> gui.server_events.conditions.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.server_events.conditions.CritsGroup - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.CritsGroup - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.CritsGroup - **DECLARES_METHOD** -> gui.server_events.conditions.CritsGroup.getCrits (Runtime class dictionary)
- gui.server_events.conditions.CritsGroup - **DECLARES_METHOD** -> gui.server_events.conditions.CritsGroup.isNegative (Runtime class dictionary)
- gui.server_events.conditions.CritsGroup - **DECLARES_METHOD** -> gui.server_events.conditions.CritsGroup.negate (Runtime class dictionary)
- gui.server_events.conditions - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.conditions - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.server_events.conditions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.conditions.DailyXPFactor - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.DailyXPFactor - **DECLARES_METHOD** -> gui.server_events.conditions.DailyXPFactor.negate (Runtime class dictionary)
- gui.server_events.conditions.DailyXPFactor - **DECLARES_METHOD** -> gui.server_events.conditions.DailyXPFactor._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.BattleMap - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleMap - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleMap - **DECLARES_METHOD** -> gui.server_events.conditions.BattleMap.getMaps (Runtime class dictionary)
- gui.server_events.conditions.BattleMap - **DECLARES_METHOD** -> gui.server_events.conditions.BattleMap.isNegative (Runtime class dictionary)
- gui.server_events.conditions.BattleMap - **DECLARES_METHOD** -> gui.server_events.conditions.BattleMap.negate (Runtime class dictionary)
- gui.server_events.conditions.Customization - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.Customization - **DECLARES_METHOD** -> gui.server_events.conditions.Customization.negate (Runtime class dictionary)
- gui.server_events.conditions.Customization - **DECLARES_METHOD** -> gui.server_events.conditions.Customization.getValue (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable.getProgressPerGroup (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable.getUserString (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable._Cumulativable__getProgDiff (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable._Cumulativable__isProgressCompleted (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable.getKey (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable._Cumulativable__getCurrentBattleProgDiff (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable - **DECLARES_METHOD** -> gui.server_events.conditions.Cumulativable._parseProgress (Runtime class dictionary)
- gui.server_events.conditions._Condition - **INHERITS** -> gui.server_events.conditions._Typeable (Runtime class __bases__)
- gui.server_events.conditions._Condition - **DECLARES_PROPERTY** -> gui.server_events.conditions._Condition.progressID (Runtime property descriptor)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getUniqueName (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_PROPERTY** -> gui.server_events.conditions._Condition.classType (Runtime property descriptor)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getName (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getCustomTitle (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getValue (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getProgressID (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getData (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.isHidden (Runtime class dictionary)
- gui.server_events.conditions._Condition - **DECLARES_METHOD** -> gui.server_events.conditions._Condition.getCustomDescription (Runtime class dictionary)