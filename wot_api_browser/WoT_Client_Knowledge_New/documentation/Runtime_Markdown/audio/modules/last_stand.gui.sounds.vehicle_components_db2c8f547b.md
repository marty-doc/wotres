# last_stand.gui.sounds.vehicle_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/last_stand.gui.sounds.vehicle_components
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:37

## Objects

### last_stand.gui.sounds.vehicle_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/sounds/vehicle_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BOTS_ENGINE", 
    "BOTS_EXPLOSION", 
    "BigWorld", 
    "LSCommonEnemySounds", 
    "LSLootSounds", 
    "LSObeliskSounds", 
    "LootSounds", 
    "ObeliskBattleSound", 
    "SoundComponentBase", 
    "SoundGroups", 
    "absolute_import", 
    "playSound"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onAvatarReady", 
    "onVehicleKilled"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSLootSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onLootSucceed"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSLootSounds.onLootSucceed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootID, vehicleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSLootSounds"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSObeliskSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onDamageReceived"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LSObeliskSounds.onDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, _, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSObeliskSounds"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.vehicle_components.LootSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "Ally", 
    "Player"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LootSounds.Ally

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LootSounds"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.LootSounds.Player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LootSounds"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.ObeliskBattleSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIT_2D", 
    "HIT_3D"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.vehicle_components.SoundComponentBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_sessionProvider", 
    "arenaPhases", 
    "clearAndDestroy", 
    "lsBattleGuiCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.clearAndDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.vehicle_components.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

## Relationships

- last_stand.gui.sounds.vehicle_components.ObeliskBattleSound - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LSObeliskSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LSObeliskSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.LSObeliskSounds.onDamageReceived (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LSLootSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LSLootSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.LSLootSounds.onLootSucceed (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LootSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LootSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.LootSounds.Player (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LootSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.LootSounds.Ally (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.vehicle_components.SoundComponentBase.parent (Runtime property descriptor)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.SoundComponentBase.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.vehicle_components.SoundComponentBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.SoundComponentBase.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.vehicle_components.SoundComponentBase.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.SoundComponentBase.clearAndDestroy (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds - **DECLARES_METHOD** -> last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onVehicleKilled (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components - **IMPORTS** -> SoundGroups (Runtime module namespace reference)