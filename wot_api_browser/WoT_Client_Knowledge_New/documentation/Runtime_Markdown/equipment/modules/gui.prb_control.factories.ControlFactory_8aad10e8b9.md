# gui.prb_control.factories.ControlFactory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.factories.ControlFactory
- **Objects:** 14
- **Updated:** 2026-12-02 11:15:40

## Objects

### gui.prb_control.factories.ControlFactory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/factories/ControlFactory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ControlFactory", 
    "FUNCTIONAL_FLAG", 
    "LOG_DEBUG", 
    "PlayerDecorator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory._createEntityByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entityType, available, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entryType, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.ControlFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.ControlFactory.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactory.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.factories.ControlFactory.PlayerDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

## Relationships

- gui.prb_control.factories.ControlFactory.ControlFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.ControlFactory.PlayerDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)