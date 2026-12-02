# gui.prb_control.entities.base.legacy.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.legacy.listener
- **Objects:** 19
- **Updated:** 2026-12-02 11:15:08

## Objects

### gui.prb_control.entities.base.legacy.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/legacy/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ILegacyIntroListener", 
    "ILegacyListener", 
    "IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onLegacyListReceived", 
    "onLegacyRosterReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.listener.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.listener.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyListReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.legacy.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.legacy.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.legacy.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.legacy.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.listener.IPrbListener.startPrbListening (Runtime class dictionary)