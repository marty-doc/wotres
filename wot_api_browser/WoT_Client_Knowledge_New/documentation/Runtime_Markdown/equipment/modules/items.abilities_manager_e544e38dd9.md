# items.abilities_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.abilities_manager
- **Objects:** 26
- **Updated:** 2026-12-02 11:20:03

## Objects

### items.abilities_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/abilities_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AbilitiesManager", 
    "LOG_DEBUG_DEV", 
    "PerksMaxLevelConfig", 
    "_AbilityRecord", 
    "absolute_import", 
    "add", 
    "defaultdict", 
    "namedtuple", 
    "perks", 
    "typing", 
    "viewitems"
  ]
}

### items.abilities_manager.AbilitiesManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT_PRIORITY", 
    "addBuild", 
    "destroy", 
    "getPerkLevelByVehicle", 
    "getPerksByVehicle", 
    "getPerksListByVehicle", 
    "getScopesNames", 
    "modifyBuild", 
    "removePerksByVehicle", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.abilities_manager.AbilitiesManager.addBuild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

### items.abilities_manager.AbilitiesManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

**Additional Topics:** Damage and Destruction

### items.abilities_manager.AbilitiesManager.getPerkLevelByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, scopeName, perkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.abilities_manager.AbilitiesManager.getPerksByVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.abilities_manager.AbilitiesManager.getPerksListByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.abilities_manager.AbilitiesManager.getScopesNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

### items.abilities_manager.AbilitiesManager.modifyBuild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

### items.abilities_manager.AbilitiesManager.removePerksByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.abilities_manager.AbilitiesManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.AbilitiesManager"
}

### items.abilities_manager.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### items.abilities_manager.PerksMaxLevelConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getMaxPerkLevelFromConfig", 
    "getMaxPerkLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### items.abilities_manager.PerksMaxLevelConfig._getMaxPerkLevelFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, perkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.PerksMaxLevelConfig"
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### items.abilities_manager.PerksMaxLevelConfig.getMaxPerkLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.PerksMaxLevelConfig"
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### items.abilities_manager._AbilityRecord

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AbilityRecord(name, perks)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "perks"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills

### items.abilities_manager._AbilityRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager._AbilityRecord"
}

### items.abilities_manager._AbilityRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AbilityRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager._AbilityRecord"
}

### items.abilities_manager._AbilityRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AbilityRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager._AbilityRecord"
}

### items.abilities_manager._AbilityRecord.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.abilities_manager._AbilityRecord"
}

### items.abilities_manager._AbilityRecord.perks

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.abilities_manager._AbilityRecord"
}

**Additional Topics:** Crew and Skills

### items.abilities_manager.add

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

add(a, b) -- Same as a + b.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.abilities_manager.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### items.abilities_manager.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.abilities_manager.defaultdict"
}

### items.abilities_manager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.abilities_manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- items.abilities_manager.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.abilities_manager.defaultdict - **DECLARES_METHOD** -> items.abilities_manager.defaultdict.copy (Runtime class dictionary)
- items.abilities_manager._AbilityRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.abilities_manager._AbilityRecord - **DECLARES_PROPERTY** -> items.abilities_manager._AbilityRecord.name (Runtime property descriptor)
- items.abilities_manager._AbilityRecord - **DECLARES_METHOD** -> items.abilities_manager._AbilityRecord._make (Runtime class dictionary)
- items.abilities_manager._AbilityRecord - **DECLARES_PROPERTY** -> items.abilities_manager._AbilityRecord.perks (Runtime property descriptor)
- items.abilities_manager._AbilityRecord - **DECLARES_METHOD** -> items.abilities_manager._AbilityRecord._replace (Runtime class dictionary)
- items.abilities_manager._AbilityRecord - **DECLARES_METHOD** -> items.abilities_manager._AbilityRecord._asdict (Runtime class dictionary)
- items.abilities_manager - **IMPORTS** -> items.perks (Runtime module namespace reference)
- items.abilities_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- items.abilities_manager.PerksMaxLevelConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.abilities_manager.PerksMaxLevelConfig - **DECLARES_METHOD** -> items.abilities_manager.PerksMaxLevelConfig.getMaxPerkLevel (Runtime class dictionary)
- items.abilities_manager.PerksMaxLevelConfig - **DECLARES_METHOD** -> items.abilities_manager.PerksMaxLevelConfig._getMaxPerkLevelFromConfig (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.reset (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.getScopesNames (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.removePerksByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.getPerksListByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.getPerksByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.destroy (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.modifyBuild (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.getPerkLevelByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager - **DECLARES_METHOD** -> items.abilities_manager.AbilitiesManager.addBuild (Runtime class dictionary)