# exchange.personal_discounts_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/exchange.personal_discounts_constants
- **Objects:** 36
- **Updated:** 2026-12-02 10:58:57

## Objects

### exchange.personal_discounts_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/exchange/personal_discounts_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DIGITAL_TEMPLATE", 
    "EXCHANGE_NAME_TO_GAME_PARAM_NAME", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EXCHANGE_RATE_TYPES", 
    "Enum", 
    "ExchangeDiscountInfo", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "ExchangeRateCoefficientType", 
    "ExchangeRateDiscountToken", 
    "ExchangeRateShowFormat", 
    "MAX_DISCOUNT_COEFFICIENT", 
    "MAX_DISCOUNT_VALUE", 
    "MAX_TIMESTAMP_VALUE", 
    "absolute_import", 
    "namedtuple"
  ]
}

### exchange.personal_discounts_constants.DIGITAL_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

([1-9]\d*((_|\.)\d+)?)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_constants.EXCHANGE_RATE_FREE_XP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

experience_translation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_constants.EXCHANGE_RATE_GOLD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold_exchange

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_constants.Enum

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

### exchange.personal_discounts_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.Enum"
}

### exchange.personal_discounts_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.Enum"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExchangeDiscountInfo(isPersonal, exchangeType, discountType, goldRateValue, resourceRateValue, showFormat, amountOfDiscount, discountLifetime, tokenName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amountOfDiscount", 
    "discountLifetime", 
    "discountType", 
    "exchangeType", 
    "goldRateValue", 
    "isPersonal", 
    "resourceRateValue", 
    "showFormat", 
    "tokenName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_constants.ExchangeDiscountInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeDiscountInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeDiscountInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.amountOfDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.discountLifetime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.discountType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.exchangeType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.isPersonal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_constants.ExchangeDiscountInfo.showFormat

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.tokenName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_constants.ExchangeDiscountType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountType"
}

### exchange.personal_discounts_constants.ExchangeRate

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExchangeRate(goldRateValue, resourceRateValue)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "goldRateValue", 
    "resourceRateValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_constants.ExchangeRate._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

### exchange.personal_discounts_constants.ExchangeRate._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeRate object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

### exchange.personal_discounts_constants.ExchangeRate._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeRate object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

### exchange.personal_discounts_constants.ExchangeRate.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

### exchange.personal_discounts_constants.ExchangeRate.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_constants.ExchangeRateCoefficientType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AMOUNT", 
    "MULTIPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_constants.ExchangeRateCoefficientType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRateCoefficientType"
}

### exchange.personal_discounts_constants.ExchangeRateDiscountToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LIMIT_TYPE", 
    "RATE_TYPE", 
    "RATE_VALUE", 
    "SHOW_FORMAT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_constants.ExchangeRateDiscountToken._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRateDiscountToken"
}

### exchange.personal_discounts_constants.ExchangeRateShowFormat

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_constants.ExchangeRateShowFormat._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRateShowFormat"
}

### exchange.personal_discounts_constants.MAX_DISCOUNT_COEFFICIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### exchange.personal_discounts_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- exchange.personal_discounts_constants.ExchangeRateCoefficientType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRateCoefficientType - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeRateCoefficientType._member_type_ (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeDiscountInfo._make (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.tokenName (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.amountOfDiscount (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeDiscountInfo._replace (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeDiscountInfo._asdict (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.discountLifetime (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.showFormat (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.isPersonal (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.exchangeType (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeDiscountInfo.discountType (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeDiscountType - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeDiscountType._member_type_ (Runtime class dictionary)
- exchange.personal_discounts_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- exchange.personal_discounts_constants.Enum - **DECLARES_METHOD** -> exchange.personal_discounts_constants.Enum._member_type_ (Runtime class dictionary)
- exchange.personal_discounts_constants.Enum - **DECLARES_METHOD** -> exchange.personal_discounts_constants.Enum._convert (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRateDiscountToken - **INHERITS** -> enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRateDiscountToken - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeRateDiscountToken._member_type_ (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRate - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeRate._make (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeRate.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeRate - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeRate._replace (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeRate._asdict (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate - **DECLARES_PROPERTY** -> exchange.personal_discounts_constants.ExchangeRate.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeRateShowFormat - **INHERITS** -> enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRateShowFormat - **DECLARES_METHOD** -> exchange.personal_discounts_constants.ExchangeRateShowFormat._member_type_ (Runtime class dictionary)