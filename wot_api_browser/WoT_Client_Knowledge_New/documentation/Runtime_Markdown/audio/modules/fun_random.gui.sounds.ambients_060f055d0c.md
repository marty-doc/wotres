# fun_random.gui.sounds.ambients

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/fun_random.gui.sounds.ambients
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:53

## Objects

### fun_random.gui.sounds.ambients

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/sounds/ambients.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleResultsEnv", 
    "FunRandomBattleResultsEnv", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.BattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.sounds.ambients.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLastWinStatus"
  ], 
  "bases": [
    "gui.sounds.ambients.BattleResultsEnv"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.sounds.ambients.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- fun_random.gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.sounds.ambients.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.sounds.ambients.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.sounds.ambients.BattleResultsEnv.stop (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.sounds.ambients.BattleResultsEnv.start (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.sounds.ambients.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv - **INHERITS** -> gui.sounds.ambients.BattleResultsEnv (Runtime class __bases__)
- fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv._getLastWinStatus (Runtime class dictionary)