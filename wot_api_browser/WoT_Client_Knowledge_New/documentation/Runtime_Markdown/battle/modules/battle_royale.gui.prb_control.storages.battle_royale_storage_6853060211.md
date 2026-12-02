# battle_royale.gui.prb_control.storages.battle_royale_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.storages.battle_royale_storage
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.gui.prb_control.storages.battle_royale_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/storages/battle_royale_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleRoyaleStorage", 
    "SessionStorage", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_determineSelection"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.suspend (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.clear (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage._determineSelection (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.release (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage._determineSelection (Runtime class dictionary)