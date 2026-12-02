# trade_in_common.constants_types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/trade_in_common.constants_types
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:06

## Objects

### trade_in_common.constants_types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/trade_in_common/constants_types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "ConversionRule", 
    "TradeInInfo", 
    "absolute_import", 
    "namedtuple"
  ]
}

### trade_in_common.constants_types.CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

trade_in_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### trade_in_common.constants_types.ConversionRule

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ConversionRule(freeExchange, sellPriceFactor, accessToken, checkVehicleAscendingLevels, visibleToEveryone, allowToBuyNotInShopVehicles)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accessToken", 
    "allowToBuyNotInShopVehicles", 
    "checkVehicleAscendingLevels", 
    "freeExchange", 
    "sellPriceFactor", 
    "visibleToEveryone"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### trade_in_common.constants_types.ConversionRule._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ConversionRule object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ConversionRule object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.accessToken

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.allowToBuyNotInShopVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

**Additional Topics:** Store and Purchases, Vehicles

### trade_in_common.constants_types.ConversionRule.checkVehicleAscendingLevels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

**Additional Topics:** Vehicles

### trade_in_common.constants_types.ConversionRule.freeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.sellPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.visibleToEveryone

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.TradeInInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TradeInInfo(sellGroupId, buyGroupId, conversionRule)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "buyGroupId", 
    "conversionRule", 
    "sellGroupId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### trade_in_common.constants_types.TradeInInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TradeInInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TradeInInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo.buyGroupId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo.conversionRule

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo.sellGroupId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- trade_in_common.constants_types.TradeInInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- trade_in_common.constants_types.TradeInInfo - **DECLARES_METHOD** -> trade_in_common.constants_types.TradeInInfo._make (Runtime class dictionary)
- trade_in_common.constants_types.TradeInInfo - **DECLARES_PROPERTY** -> trade_in_common.constants_types.TradeInInfo.conversionRule (Runtime property descriptor)
- trade_in_common.constants_types.TradeInInfo - **DECLARES_PROPERTY** -> trade_in_common.constants_types.TradeInInfo.sellGroupId (Runtime property descriptor)
- trade_in_common.constants_types.TradeInInfo - **DECLARES_PROPERTY** -> trade_in_common.constants_types.TradeInInfo.buyGroupId (Runtime property descriptor)
- trade_in_common.constants_types.TradeInInfo - **DECLARES_METHOD** -> trade_in_common.constants_types.TradeInInfo._replace (Runtime class dictionary)
- trade_in_common.constants_types.TradeInInfo - **DECLARES_METHOD** -> trade_in_common.constants_types.TradeInInfo._asdict (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- trade_in_common.constants_types.ConversionRule - **DECLARES_PROPERTY** -> trade_in_common.constants_types.ConversionRule.visibleToEveryone (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule - **DECLARES_METHOD** -> trade_in_common.constants_types.ConversionRule._make (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule - **DECLARES_PROPERTY** -> trade_in_common.constants_types.ConversionRule.freeExchange (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule - **DECLARES_METHOD** -> trade_in_common.constants_types.ConversionRule._replace (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule - **DECLARES_PROPERTY** -> trade_in_common.constants_types.ConversionRule.allowToBuyNotInShopVehicles (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule - **DECLARES_METHOD** -> trade_in_common.constants_types.ConversionRule._asdict (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule - **DECLARES_PROPERTY** -> trade_in_common.constants_types.ConversionRule.checkVehicleAscendingLevels (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule - **DECLARES_PROPERTY** -> trade_in_common.constants_types.ConversionRule.accessToken (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule - **DECLARES_PROPERTY** -> trade_in_common.constants_types.ConversionRule.sellPriceFactor (Runtime property descriptor)