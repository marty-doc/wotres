# InBattleUpgradesAvatar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/InBattleUpgradesAvatar
- **Objects:** 10
- **Updated:** 2026-12-02 10:56:55

## Objects

### InBattleUpgradesAvatar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/InBattleUpgradesAvatar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "ITEM_TYPES", 
    "InBattleUpgradesAvatar", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "absolute_import", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### InBattleUpgradesAvatar.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### InBattleUpgradesAvatar.InBattleUpgradesAvatar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_InBattleUpgradesAvatar__upgradeVehicleGun", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "testAvatarMethod", 
    "vehicleUpgradeResponse"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### InBattleUpgradesAvatar.InBattleUpgradesAvatar._InBattleUpgradesAvatar__upgradeVehicleGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.testAvatarMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.vehicleUpgradeResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCDs, reasons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### InBattleUpgradesAvatar.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### InBattleUpgradesAvatar.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

## Relationships

- InBattleUpgradesAvatar - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- InBattleUpgradesAvatar - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- InBattleUpgradesAvatar - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar - **DECLARES_METHOD** -> InBattleUpgradesAvatar.InBattleUpgradesAvatar.onLeaveWorld (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar - **DECLARES_METHOD** -> InBattleUpgradesAvatar.InBattleUpgradesAvatar.testAvatarMethod (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar - **DECLARES_METHOD** -> InBattleUpgradesAvatar.InBattleUpgradesAvatar.onEnterWorld (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar - **DECLARES_METHOD** -> InBattleUpgradesAvatar.InBattleUpgradesAvatar._InBattleUpgradesAvatar__upgradeVehicleGun (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar - **DECLARES_METHOD** -> InBattleUpgradesAvatar.InBattleUpgradesAvatar.vehicleUpgradeResponse (Runtime class dictionary)
- InBattleUpgradesAvatar - **IMPORTS** -> BigWorld (Runtime module namespace reference)