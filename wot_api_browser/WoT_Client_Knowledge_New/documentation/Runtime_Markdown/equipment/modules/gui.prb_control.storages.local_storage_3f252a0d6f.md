# gui.prb_control.storages.local_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.storages.local_storage
- **Objects:** 26
- **Updated:** 2026-12-02 11:15:49

## Objects

### gui.prb_control.storages.local_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/local_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "LocalStorage", 
    "QUEUE_TYPE", 
    "RecentPrbStorage", 
    "SessionStorage", 
    "collectCanSelectPrbEntity", 
    "createByAvatar"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.storages.local_storage.LocalStorage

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

### gui.prb_control.storages.local_storage.LocalStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.LocalStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.LocalStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.LocalStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.local_storage.LocalStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.local_storage.LocalStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.LocalStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.LocalStorage.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.storages.local_storage.RecentPrbStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_queueType", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "queueType"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.RecentPrbStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.RecentPrbStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.local_storage.RecentPrbStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.local_storage.RecentPrbStorage.queueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.storages.local_storage.SessionStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.SessionStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.SessionStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.SessionStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.local_storage.SessionStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.local_storage.SessionStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.SessionStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.local_storage.collectCanSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.storages.local_storage.createByAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- gui.prb_control.storages.local_storage.SessionStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.local_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.SessionStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.SessionStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.SessionStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.SessionStorage.release (Runtime class dictionary)
- gui.prb_control.storages.local_storage.RecentPrbStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.local_storage.RecentPrbStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.RecentPrbStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.local_storage.RecentPrbStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.RecentPrbStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.local_storage.RecentPrbStorage - **DECLARES_PROPERTY** -> gui.prb_control.storages.local_storage.RecentPrbStorage.queueType (Runtime property descriptor)
- gui.prb_control.storages.local_storage.RecentPrbStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.RecentPrbStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.local_storage.LocalStorage.release (Runtime class dictionary)