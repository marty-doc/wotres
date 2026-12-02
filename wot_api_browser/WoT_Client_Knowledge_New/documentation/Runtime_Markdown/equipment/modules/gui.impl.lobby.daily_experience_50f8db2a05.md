# gui.impl.lobby.daily_experience

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.daily_experience
- **Objects:** 5
- **Updated:** 2026-12-02 11:11:43

## Objects

### gui.impl.lobby.daily_experience

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/daily_experience/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "daily_experience_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "states"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.daily_experience - **IMPORTS** -> gui.impl.lobby.daily_experience.states (Runtime module namespace reference)
- gui.impl.lobby.daily_experience - **IMPORTS** -> gui.impl.lobby.daily_experience.daily_experience_view (Runtime module namespace reference)