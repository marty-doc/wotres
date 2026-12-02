# gui.prb_control.storages.prb_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.storages.prb_storage
- **Objects:** 13
- **Updated:** 2026-12-02 11:15:50

## Objects

### gui.prb_control.storages.prb_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/prb_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LocalStorage", 
    "TrainingStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage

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

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.LocalStorage.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.prb_storage.TrainingStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaGuiType", 
    "clear", 
    "isObserver", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.prb_storage.TrainingStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.TrainingStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.prb_storage.TrainingStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.prb_storage.TrainingStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- gui.prb_control.storages.prb_storage.LocalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.LocalStorage.release (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.TrainingStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.prb_storage.TrainingStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.TrainingStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.prb_storage.TrainingStorage - **DECLARES_METHOD** -> gui.prb_control.storages.prb_storage.TrainingStorage.clear (Runtime class dictionary)