# gui.prb_control.factories.composite

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.factories.composite
- **Objects:** 51
- **Updated:** 2026-12-02 11:15:42

## Objects

### gui.prb_control.factories.composite

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/factories/composite.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "ControlFactoryComposite", 
    "FUNCTIONAL_FLAG", 
    "LOG_ERROR", 
    "LegacyFactory", 
    "PreQueueFactory", 
    "SoftException", 
    "UnitFactory", 
    "_ORDER_TO_CREATE"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.ControlFactory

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

### gui.prb_control.factories.composite.ControlFactory._createEntityByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entityType, available, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.ControlFactory._createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactory._createEntryByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entryType, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.ControlFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity", 
    "get"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.ControlFactoryComposite.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.FUNCTIONAL_FLAG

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

### gui.prb_control.factories.composite.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LegacyFactory__createByAccountState", 
    "_LegacyFactory__createByFlags", 
    "_LegacyFactory__createByPrbType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory._LegacyFactory__createByAccountState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory._LegacyFactory__createByFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory._LegacyFactory__createByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.LegacyFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.LegacyFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.LegacyFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.PreQueueFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PreQueueFactory__createByQueueType", 
    "_PreQueueFactory__createDefaultEntity", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory._PreQueueFactory__createByQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory._PreQueueFactory__createDefaultEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.PreQueueFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.PreQueueFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.composite.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.factories.composite.UnitFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_UnitFactory__createByAccountState", 
    "_UnitFactory__createByFlags", 
    "_UnitFactory__createByPrbType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory._UnitFactory__createByAccountState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory._UnitFactory__createByFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory._UnitFactory__createByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.composite.UnitFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.composite.UnitFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.composite.UnitFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

## Relationships

- gui.prb_control.factories.composite.ControlFactoryComposite - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.get (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.clear (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.createEntry (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.createEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactoryComposite.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory._PreQueueFactory__createByQueueType (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.PreQueueFactory._PreQueueFactory__createDefaultEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory._UnitFactory__createByPrbType (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory._UnitFactory__createByAccountState (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory._UnitFactory__createByFlags (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.UnitFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.composite.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.composite.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.composite.ControlFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.composite.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory._LegacyFactory__createByFlags (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory._LegacyFactory__createByPrbType (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.composite.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.composite.LegacyFactory._LegacyFactory__createByAccountState (Runtime class dictionary)
- gui.prb_control.factories.composite.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)