# account_helpers.premium_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.premium_info
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.premium_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/premium_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PREMIUM_TYPE", 
    "PremiumInfo", 
    "absolute_import"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.premium_info.PREMIUM_TYPE"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.premium_info.PREMIUM_TYPE"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "data", 
    "isActivePremium", 
    "isPremium", 
    "totalPremiumExpiryTime", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.premium_info.PremiumInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawPremiumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

**Additional Topics:** Store and Purchases

## Relationships

- account_helpers.premium_info.PremiumInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.premium_info.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.premium_info.PremiumInfo.activePremiumType (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.premium_info.PremiumInfo.isPremium (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo - **DECLARES_METHOD** -> account_helpers.premium_info.PremiumInfo.update (Runtime class dictionary)
- account_helpers.premium_info.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.premium_info.PremiumInfo.activePremiumExpiryTime (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.premium_info.PremiumInfo.totalPremiumExpiryTime (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.premium_info.PremiumInfo.data (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo - **DECLARES_METHOD** -> account_helpers.premium_info.PremiumInfo.isActivePremium (Runtime class dictionary)
- account_helpers.premium_info.PREMIUM_TYPE - **DECLARES_METHOD** -> account_helpers.premium_info.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- account_helpers.premium_info.PREMIUM_TYPE - **DECLARES_METHOD** -> account_helpers.premium_info.PREMIUM_TYPE.initialData (Runtime class dictionary)