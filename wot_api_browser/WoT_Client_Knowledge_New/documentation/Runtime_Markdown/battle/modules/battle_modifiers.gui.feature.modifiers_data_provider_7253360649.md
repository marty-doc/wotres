# battle_modifiers.gui.feature.modifiers_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers.gui.feature.modifiers_data_provider
- **Objects:** 30
- **Updated:** 2026-12-02 10:57:28

## Objects

### battle_modifiers.gui.feature.modifiers_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Any", 
    "BattleModifiers", 
    "GameplayImpact", 
    "ModifiersDataProvider", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._BattleModifiers__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.GameplayImpact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider._readClientDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomainModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.isHiddenModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.feature.modifiers_data_provider.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.Tuple"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers.gui.feature.modifiers_data_provider.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.Tuple - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.Tuple._gorg (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.GameplayImpact - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.get (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.domain (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromConfig (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsModification (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVehicleModification (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.retrieveDescr (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.id (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveScope (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.descr (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromDescr (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveDomain (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.scope (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomains (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider - **DECLARES_METHOD** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider._readClientDomain (Runtime class dictionary)