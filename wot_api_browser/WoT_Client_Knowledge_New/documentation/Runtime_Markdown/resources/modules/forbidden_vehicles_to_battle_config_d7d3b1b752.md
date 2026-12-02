# forbidden_vehicles_to_battle_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/forbidden_vehicles_to_battle_config
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:57

## Objects

### forbidden_vehicles_to_battle_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/forbidden_vehicles_to_battle_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CONFIG_FILE", 
    "ResMgr", 
    "absolute_import", 
    "g_forbiddenVehiclesToBattle", 
    "getForbiddenForBattleVehicles", 
    "loadForbiddenVehiclesToBattleCfg", 
    "makeVehicleTypeCompDescrByName", 
    "readConfig"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/vehicles/common/forbidden_vehicles_to_battle_config.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "forbidden_vehicles_to_battle_config.ResMgr"
}

### forbidden_vehicles_to_battle_config.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "forbidden_vehicles_to_battle_config.ResMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.getForbiddenForBattleVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.loadForbiddenVehiclesToBattleCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### forbidden_vehicles_to_battle_config.readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- forbidden_vehicles_to_battle_config.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- forbidden_vehicles_to_battle_config.ResMgr - **DECLARES_METHOD** -> forbidden_vehicles_to_battle_config.ResMgr.purge (Runtime class dictionary)
- forbidden_vehicles_to_battle_config.ResMgr - **DECLARES_METHOD** -> forbidden_vehicles_to_battle_config.ResMgr.openSection (Runtime class dictionary)