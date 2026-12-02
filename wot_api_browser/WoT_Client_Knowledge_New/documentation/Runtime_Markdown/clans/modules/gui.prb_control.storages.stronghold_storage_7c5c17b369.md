# gui.prb_control.storages.stronghold_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.storages.stronghold_storage
- **Objects:** 16
- **Updated:** 2026-12-02 11:15:50

## Objects

### gui.prb_control.storages.stronghold_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/stronghold_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LocalStorage", 
    "StrongholdStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.LocalStorage.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.StrongholdStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_animationIdx", 
    "clear", 
    "fini", 
    "getActiveAnimationIdx", 
    "setActiveAnimationIdx", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.StrongholdStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.StrongholdStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.StrongholdStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.StrongholdStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.StrongholdStorage.getActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.StrongholdStorage"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.StrongholdStorage.setActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.StrongholdStorage"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.prb_control.storages.stronghold_storage.StrongholdStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.stronghold_storage.StrongholdStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.storages.stronghold_storage.StrongholdStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.stronghold_storage.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.StrongholdStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.StrongholdStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.StrongholdStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.StrongholdStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.StrongholdStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.stronghold_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.stronghold_storage.LocalStorage.release (Runtime class dictionary)