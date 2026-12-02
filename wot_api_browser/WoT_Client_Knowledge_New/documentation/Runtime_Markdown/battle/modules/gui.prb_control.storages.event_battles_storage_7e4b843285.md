# gui.prb_control.storages.event_battles_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prb_control.storages.event_battles_storage
- **Objects:** 10
- **Updated:** 2026-12-02 11:15:49

## Objects

### gui.prb_control.storages.event_battles_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/event_battles_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "EventBattlesStorage", 
    "SessionStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.ARENA_GUI_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.EventBattlesStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.event_battles_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.event_battles_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.event_battles_storage.SessionStorage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.event_battles_storage.SessionStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.event_battles_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.storages.event_battles_storage.SessionStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.event_battles_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.storages.event_battles_storage.EventBattlesStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.event_battles_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.event_battles_storage.SessionStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.event_battles_storage.SessionStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.event_battles_storage.SessionStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.event_battles_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.event_battles_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.event_battles_storage.SessionStorage.release (Runtime class dictionary)