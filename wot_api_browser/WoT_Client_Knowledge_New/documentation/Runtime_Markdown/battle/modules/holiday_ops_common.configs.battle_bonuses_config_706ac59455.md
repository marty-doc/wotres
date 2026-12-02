# holiday_ops_common.configs.battle_bonuses_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/holiday_ops_common.configs.battle_bonuses_config
- **Objects:** 26
- **Updated:** 2026-12-02 11:19:55

## Objects

### holiday_ops_common.configs.battle_bonuses_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleBonusApplier", 
    "BattleBonusesConfig", 
    "BattleBonusesConsts", 
    "Callable", 
    "Dict", 
    "List", 
    "MAX_ATMOSPHERE_LVL", 
    "MAX_VEHICLE_LEVEL", 
    "Optional", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleBonusApplier__getBonusData", 
    "_BattleBonusApplier__mergeBonusData", 
    "getBonusStatus", 
    "getDependenciesCount", 
    "mergeBonusData", 
    "mergeBonusDataForToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, choiceID, battleBonusesConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__mergeBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusData, bonuses, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getBonusStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getDependenciesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleBonusesConfig, inventoryCounter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusData, bonusType, choiceID, battleBonusesConfig, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusDataForToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusData, bonusType, choiceID, battleBonusesConfig, tokenID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_config", 
    "getBonusesByType", 
    "getBonusesChoiceByType", 
    "getCurrencyBonuses", 
    "getDependencies", 
    "getXPBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesChoiceByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getCurrencyBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getXPBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_BONUSES_TYPES", 
    "APPLICABLE", 
    "BATTLE_BONUSES", 
    "BONUSES_SECTION", 
    "CHOOSABLE_BONUS_ID", 
    "CHOOSABLE_BONUS_NAME", 
    "CONFIG_NAME", 
    "CURRENCY_BONUSES", 
    "DEPENDENCIES", 
    "HO_CREDITS_FACTOR", 
    "HO_FREE_XP_FACTOR", 
    "HO_TANKMEN_XP_FACTOR", 
    "HO_XP_FACTOR", 
    "LEVEL_ERROR", 
    "VEHICLE_ERROR", 
    "XP_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.Callable"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.Dict"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.List"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.MAX_ATMOSPHERE_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### holiday_ops_common.configs.battle_bonuses_config.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops_common.configs.battle_bonuses_config.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getXPBonuses (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getDependencies (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesChoiceByType (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getCurrencyBonuses (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesByType (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.List - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.List._gorg (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Callable - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.Callable._gorg (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__mergeBonusData (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getDependenciesCount (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__getBonusData (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusData (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getBonusStatus (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusDataForToken (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Dict - **DECLARES_METHOD** -> holiday_ops_common.configs.battle_bonuses_config.Dict._gorg (Runtime class dictionary)