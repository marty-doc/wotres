# gui.prb_control.storages.tournament_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.storages.tournament_storage
- **Objects:** 16
- **Updated:** 2026-12-02 11:15:50

## Objects

### gui.prb_control.storages.tournament_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/tournament_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LocalStorage", 
    "TournamentStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage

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

### gui.prb_control.storages.tournament_storage.LocalStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.LocalStorage.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.TournamentStorage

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

### gui.prb_control.storages.tournament_storage.TournamentStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.TournamentStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.TournamentStorage.getActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.TournamentStorage.setActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.prb_control.storages.tournament_storage.TournamentStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.storages.tournament_storage.TournamentStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.tournament_storage.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.TournamentStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.TournamentStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.TournamentStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.TournamentStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.TournamentStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.tournament_storage.LocalStorage.release (Runtime class dictionary)