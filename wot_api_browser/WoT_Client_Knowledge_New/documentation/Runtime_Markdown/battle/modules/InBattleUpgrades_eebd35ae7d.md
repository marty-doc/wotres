# InBattleUpgrades

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/InBattleUpgrades
- **Objects:** 13
- **Updated:** 2026-12-02 10:56:55

## Objects

### InBattleUpgrades

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/InBattleUpgrades.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "InBattleUpgrades", 
    "UpgradeInProgressComponent", 
    "absolute_import", 
    "noexcept", 
    "onBattleRoyalePrerequisites"
  ]
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgrades.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### InBattleUpgrades.InBattleUpgrades

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_InBattleUpgrades__onVehicleUpgraded", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onVehicleUpgraded", 
    "set_upgradeReadinessTime", 
    "testClientMethod", 
    "upgradeVehicle"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgrades.InBattleUpgrades._InBattleUpgrades__onVehicleUpgraded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### InBattleUpgrades.InBattleUpgrades.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgrades.InBattleUpgrades.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgrades.InBattleUpgrades.onVehicleUpgraded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### InBattleUpgrades.InBattleUpgrades.set_upgradeReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgrades.InBattleUpgrades.testClientMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### InBattleUpgrades.InBattleUpgrades.upgradeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgrades.InBattleUpgrades"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### InBattleUpgrades.UpgradeInProgressComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### InBattleUpgrades.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgrades.onBattleRoyalePrerequisites

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, oldTypeDescriptor, forceReloading)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- InBattleUpgrades.UpgradeInProgressComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- InBattleUpgrades.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- InBattleUpgrades - **IMPORTS** -> CGF (Runtime module namespace reference)
- InBattleUpgrades.InBattleUpgrades - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades.onVehicleUpgraded (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades.onEnterWorld (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades._InBattleUpgrades__onVehicleUpgraded (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades.upgradeVehicle (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades.onLeaveWorld (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades.testClientMethod (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades - **DECLARES_METHOD** -> InBattleUpgrades.InBattleUpgrades.set_upgradeReadinessTime (Runtime class dictionary)
- InBattleUpgrades - **IMPORTS** -> BigWorld (Runtime module namespace reference)