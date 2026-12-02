# gui.server_events.personal_progress.collectors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.personal_progress.collectors
- **Objects:** 33
- **Updated:** 2026-12-02 11:16:19

## Objects

### gui.server_events.personal_progress.collectors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/personal_progress/collectors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleBodyProgressCollector", 
    "BattleHeaderProgressCollector", 
    "BattleProgressCollector", 
    "BattleUniqueProgressCollector", 
    "BodyProgressCollector", 
    "CONTAINER", 
    "ChangedProgressCollector", 
    "ClientProgressCollector", 
    "HeaderProgressCollector", 
    "LobbyBodyProgressCollector", 
    "LobbyHeaderProgressCollector", 
    "LobbyProgressCollector", 
    "ProgressWithTimerCollector", 
    "QUEST_PROGRESS_STATE", 
    "SubQuestProgressCollector", 
    "UniqueProgressCollector", 
    "VISIBLE_SCOPE", 
    "quest_progress", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleBodyProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleBodyProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleBodyProgressCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleProgressCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BodyProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.BodyProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.BodyProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.ChangedProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.BattleBodyProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.ChangedProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.ChangedProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.ClientProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "collect", 
    "validate"
  ], 
  "bases": [
    "quest_progress.IDataCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.ClientProgressCollector.collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.ClientProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.ClientProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.ClientProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.HeaderProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.HeaderProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.HeaderProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.LobbyProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.LobbyProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.LobbyProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.ProgressWithTimerCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.BattleBodyProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.personal_progress.collectors.ProgressWithTimerCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.ProgressWithTimerCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.QUEST_PROGRESS_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_progress.collectors.SubQuestProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isMain", 
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_progress.collectors.SubQuestProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_progress.collectors.UniqueProgressCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.collectors.UniqueProgressCollector.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.collectors.UniqueProgressCollector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.personal_progress.collectors.VISIBLE_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "HANGAR"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.personal_progress.collectors.ProgressWithTimerCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.BattleBodyProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.ProgressWithTimerCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.ProgressWithTimerCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleBodyProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleBodyProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.BattleBodyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ChangedProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.BattleBodyProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.ChangedProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.ChangedProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors - **IMPORTS** -> quest_progress (Runtime module namespace reference)
- gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.LobbyProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.LobbyProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.LobbyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.HeaderProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.HeaderProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.HeaderProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ClientProgressCollector - **INHERITS** -> quest_progress.IDataCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.ClientProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.ClientProgressCollector.collect (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ClientProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.ClientProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BodyProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BodyProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.BodyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.UniqueProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.UniqueProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.UniqueProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.SubQuestProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.SubQuestProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.SubQuestProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleProgressCollector - **INHERITS** -> gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleProgressCollector - **DECLARES_METHOD** -> gui.server_events.personal_progress.collectors.BattleProgressCollector.validate (Runtime class dictionary)