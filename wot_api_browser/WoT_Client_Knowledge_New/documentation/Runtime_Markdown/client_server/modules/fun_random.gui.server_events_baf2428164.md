# fun_random.gui.server_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/fun_random.gui.server_events
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:52

## Objects

### fun_random.gui.server_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/server_events/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FunProgressionTriggerQuestBuilder", 
    "FunProgressionUnlimitedTriggerQuestBuilder", 
    "absolute_import", 
    "event_items", 
    "registerFunRandomQuests", 
    "registerQuestBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.FunProgressionTriggerQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.FunProgressionTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.FunProgressionTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.registerFunRandomQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.registerQuestBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questBuilder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- fun_random.gui.server_events.FunProgressionTriggerQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.FunProgressionTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events - **IMPORTS** -> fun_random.gui.server_events.event_items (Runtime module namespace reference)