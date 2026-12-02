# pet_system_common.PetPromoConfig

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pet_system_common.PetPromoConfig
- **Objects:** 11
- **Updated:** 2026-12-02 11:22:27

## Objects

### pet_system_common.PetPromoConfig

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/pet_system_common/PetPromoConfig.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "INVALID_PET_NAME_ID", 
    "PetPromoConfig", 
    "PetPromoConsts", 
    "PromoSource", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.INVALID_PET_NAME_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getAvailablePets", 
    "getPets", 
    "getShopUrl", 
    "getSources", 
    "getUrl", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConfig.getAvailablePets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedPetsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConfig.getPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConfig.getShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, Store and Purchases

### pet_system_common.PetPromoConfig.PetPromoConfig.getSources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConfig.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConfig.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PetPromoConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIG_NAME", 
    "INGAME_LINK", 
    "IS_ENABLED", 
    "PET", 
    "PETS", 
    "PET_ID", 
    "SHOP_URL", 
    "SOURCES", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetPromoConfig.PromoSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "QUEST_PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

## Relationships

- pet_system_common.PetPromoConfig.PetPromoConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.PetPromoConfig.PetPromoConfig - **DECLARES_METHOD** -> pet_system_common.PetPromoConfig.PetPromoConfig.getSources (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig - **DECLARES_METHOD** -> pet_system_common.PetPromoConfig.PetPromoConfig.getPets (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig - **DECLARES_METHOD** -> pet_system_common.PetPromoConfig.PetPromoConfig.getUrl (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig - **DECLARES_METHOD** -> pet_system_common.PetPromoConfig.PetPromoConfig.isEnabled (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig - **DECLARES_METHOD** -> pet_system_common.PetPromoConfig.PetPromoConfig.getAvailablePets (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig - **DECLARES_METHOD** -> pet_system_common.PetPromoConfig.PetPromoConfig.getShopUrl (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.PetPromoConfig.PromoSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.PetPromoConfig - **IMPORTS** -> typing (Runtime module namespace reference)