# exchange.personal_discounts_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/exchange.personal_discounts_helper
- **Objects:** 35
- **Updated:** 2026-12-02 10:58:57

## Objects

### exchange.personal_discounts_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/exchange/personal_discounts_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ExchangeDiscountInfo", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "ExchangeRateShowFormat", 
    "_logger", 
    "absolute_import", 
    "calculateGoldExchange", 
    "calculateGoldExchangeWithDiscounts", 
    "calculateRequiredGoldFromSelectedResource", 
    "calculateResourceExchangeWithDiscounts", 
    "createCommonDiscount", 
    "division", 
    "getDiscountsRequiredForExchange", 
    "getPersonalDiscountsAndCommonDiscount", 
    "isExchangeRateDiscountAvailable", 
    "logging", 
    "math", 
    "sortExchangeRatesDiscounts", 
    "sortExchangeRatesDiscountsKey", 
    "typing"
  ]
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo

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

### exchange.personal_discounts_helper.ExchangeDiscountInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeDiscountInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeDiscountInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.amountOfDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.discountLifetime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.discountType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.exchangeType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.isPersonal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_helper.ExchangeDiscountInfo.showFormat

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.tokenName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountType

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

### exchange.personal_discounts_helper.ExchangeDiscountType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountType"
}

### exchange.personal_discounts_helper.ExchangeRate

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

### exchange.personal_discounts_helper.ExchangeRate._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeRate object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeRate object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_helper.ExchangeRateShowFormat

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

### exchange.personal_discounts_helper.ExchangeRateShowFormat._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRateShowFormat"
}

### exchange.personal_discounts_helper._logger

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

### exchange.personal_discounts_helper.calculateGoldExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount, goldExchangeAmount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.calculateGoldExchangeWithDiscounts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldExchangeAmount, defaultRate, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.calculateRequiredGoldFromSelectedResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount, resourceAmount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_helper.calculateResourceExchangeWithDiscounts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, resourceAmount, defaultRate, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### exchange.personal_discounts_helper.createCommonDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeType, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.getDiscountsRequiredForExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldExchangeAmount, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.getPersonalDiscountsAndCommonDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.isExchangeRateDiscountAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.sortExchangeRatesDiscounts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discountsInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### exchange.personal_discounts_helper.sortExchangeRatesDiscountsKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- exchange.personal_discounts_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- exchange.personal_discounts_helper.ExchangeDiscountType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeDiscountType - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeDiscountType._member_type_ (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeRate - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeRate._make (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeRate.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeRate - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeRate._replace (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeRate._asdict (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeRate.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeRateShowFormat - **INHERITS** -> enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeRateShowFormat - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeRateShowFormat._member_type_ (Runtime class dictionary)
- exchange.personal_discounts_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeDiscountInfo._make (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.tokenName (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.amountOfDiscount (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeDiscountInfo._replace (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_METHOD** -> exchange.personal_discounts_helper.ExchangeDiscountInfo._asdict (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.discountLifetime (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.showFormat (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.isPersonal (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.exchangeType (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo - **DECLARES_PROPERTY** -> exchange.personal_discounts_helper.ExchangeDiscountInfo.discountType (Runtime property descriptor)
- exchange.personal_discounts_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- exchange.personal_discounts_helper - **IMPORTS** -> math (Runtime module namespace reference)