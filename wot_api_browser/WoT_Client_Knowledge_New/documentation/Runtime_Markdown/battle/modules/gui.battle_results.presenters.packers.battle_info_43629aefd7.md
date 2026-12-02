# gui.battle_results.presenters.packers.battle_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.battle_info
- **Objects:** 12
- **Updated:** 2026-12-02 11:04:33

## Objects

### gui.battle_results.presenters.packers.battle_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/battle_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleInfo", 
    "IBattleResultsPacker", 
    "_RECORD", 
    "getArenaNameStr", 
    "getRegularFinishResultResource"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.BattleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getFinishReasonResource", 
    "_getWinStatus", 
    "_packTeamResult", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.BattleInfo._getFinishReasonResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.battle_info.BattleInfo._getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.BattleInfo._packTeamResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, reusable, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.BattleInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.getArenaNameStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.battle_info.getRegularFinishResultResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.battle_info.BattleInfo - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.battle_info.BattleInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.battle_info.BattleInfo._getFinishReasonResource (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.battle_info.BattleInfo._getWinStatus (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.battle_info.BattleInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.battle_info.BattleInfo._packTeamResult (Runtime class dictionary)