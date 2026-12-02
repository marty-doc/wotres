# holiday_ops_common.configs.gift_machine_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.configs.gift_machine_config
- **Objects:** 14
- **Updated:** 2026-12-02 11:19:56

## Objects

### holiday_ops_common.configs.gift_machine_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Callable", 
    "Dict", 
    "GiftMachineConfig", 
    "GiftMachineConsts", 
    "Optional", 
    "absolute_import", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.Callable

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

**Additional Topics:** Client-Server Communication, Python API and Object Model, Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.Dict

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

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.Dict"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_config", 
    "checkDependencies", 
    "getCoinID", 
    "getCoinPrice", 
    "getCoinType", 
    "getDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.checkDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyLevel, tokensCountGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.GiftMachineConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GIFT_MACHINE_COIN_ID", 
    "GIFT_MACHINE_COIN_PRICE", 
    "GIFT_MACHINE_COIN_TYPE", 
    "GIFT_MACHINE_DEPENDENCIES", 
    "LEVEL_DEPENDENCY", 
    "TOKENS_DEPENDENCY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.gift_machine_config.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- holiday_ops_common.configs.gift_machine_config.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Callable - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.Callable._gorg (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Dict - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.Dict._gorg (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinType (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinPrice (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getDependencies (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinID (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.checkDependencies (Runtime class dictionary)