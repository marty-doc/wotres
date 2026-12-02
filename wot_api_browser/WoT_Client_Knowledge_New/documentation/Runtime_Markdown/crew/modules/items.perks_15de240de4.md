# items.perks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.perks
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:14

## Objects

### items.perks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/perks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Cache", 
    "ITEM_DEFS_PATH", 
    "PerksCashe", 
    "_PERK_XML_PATH", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "readPerksCacheFromXML"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.perks.Cache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Cache__perks", 
    "initPerks", 
    "perks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.perks.Cache.initPerks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.perks.Cache"
}

**Additional Topics:** Equipment and Consumables

### items.perks.Cache.perks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.perks.Cache"
}

**Additional Topics:** Equipment and Consumables

### items.perks.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### items.perks.PerksCashe

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "validatePerk"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.perks.PerksCashe.validatePerk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.perks.PerksCashe"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### items.perks._PERK_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/perks/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### items.perks.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preloadEverything)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.perks.readPerksCacheFromXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, folder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- items.perks.Cache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.perks.Cache - **DECLARES_PROPERTY** -> items.perks.Cache.perks (Runtime property descriptor)
- items.perks.Cache - **DECLARES_METHOD** -> items.perks.Cache.initPerks (Runtime class dictionary)
- items.perks.PerksCashe - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.perks.PerksCashe - **DECLARES_METHOD** -> items.perks.PerksCashe.validatePerk (Runtime class dictionary)