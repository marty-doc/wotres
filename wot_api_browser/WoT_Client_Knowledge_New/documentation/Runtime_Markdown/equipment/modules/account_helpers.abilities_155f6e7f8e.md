# account_helpers.abilities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.abilities
- **Objects:** 25
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.abilities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/abilities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AbilitiesHelper", 
    "AbilitiesManager", 
    "AccountCommands", 
    "absolute_import", 
    "range"
  ]
}

### account_helpers.abilities.AbilitiesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "abilitiesManager", 
    "addPerks", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetPerks", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.abilities.AbilitiesHelper.abilitiesManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.addPerks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

**Additional Topics:** Crew and Skills

### account_helpers.abilities.AbilitiesHelper.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.resetPerks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

**Additional Topics:** Crew and Skills

### account_helpers.abilities.AbilitiesHelper.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesManager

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

### account_helpers.abilities.AbilitiesManager.addBuild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

**Additional Topics:** Damage and Destruction

### account_helpers.abilities.AbilitiesManager.getPerkLevelByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, scopeName, perkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.abilities.AbilitiesManager.getPerksByVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.abilities.AbilitiesManager.getPerksListByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.abilities.AbilitiesManager.getScopesNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.modifyBuild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.removePerksByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.abilities.AbilitiesManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### account_helpers.abilities.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.range"
}

## Relationships

- account_helpers.abilities - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.abilities.AbilitiesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.abilities.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesHelper.addPerks (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesHelper.setAccount (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesHelper.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesHelper.resetPerks (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper - **DECLARES_PROPERTY** -> account_helpers.abilities.AbilitiesHelper.abilitiesManager (Runtime property descriptor)
- account_helpers.abilities.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- account_helpers.abilities.range - **DECLARES_METHOD** -> account_helpers.abilities.range.count (Runtime class dictionary)
- account_helpers.abilities.range - **DECLARES_METHOD** -> account_helpers.abilities.range.index (Runtime class dictionary)
- account_helpers.abilities.range - **DECLARES_PROPERTY** -> account_helpers.abilities.range.stop (Runtime property descriptor)
- account_helpers.abilities.range - **DECLARES_PROPERTY** -> account_helpers.abilities.range.start (Runtime property descriptor)
- account_helpers.abilities.range - **DECLARES_PROPERTY** -> account_helpers.abilities.range.step (Runtime property descriptor)
- account_helpers.abilities.range - **DECLARES_METHOD** -> account_helpers.abilities.range._newrange__getitem_slice (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.reset (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.getScopesNames (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.removePerksByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.getPerksListByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.getPerksByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.destroy (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.modifyBuild (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.getPerkLevelByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager - **DECLARES_METHOD** -> account_helpers.abilities.AbilitiesManager.addBuild (Runtime class dictionary)