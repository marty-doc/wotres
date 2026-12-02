# gui.sounds.filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.sounds.filters
- **Objects:** 53
- **Updated:** 2026-12-02 11:17:37

## Objects

### gui.sounds.filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/filters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "EmptySoundFilter", 
    "Events", 
    "SoundFilters", 
    "States", 
    "StatesGroup", 
    "WWISE", 
    "WWISEBattleMattersFilter", 
    "WWISEBattlePassFilter", 
    "WWISEEventPageFilter", 
    "WWISEFilteredHangarFilter", 
    "WWISEHangarOverlayFilter", 
    "WWISEHangarTasksDailyFilter", 
    "WWISEHangarTasksFilter", 
    "WWISEHangarTasksMissionsFilter", 
    "WWISEMarathonPageFilter", 
    "_OFF_PATTERN", 
    "_ON_PATTERN", 
    "_SoundFilterAbstract", 
    "_StateKeeper", 
    "_WWISEStateAmbient", 
    "_filters", 
    "_selectFilter", 
    "_setState", 
    "_switchOverlaySoundFilter", 
    "get", 
    "getEmptyFilter", 
    "switchHangarFilteredFilter", 
    "switchHangarOverlaySoundFilter", 
    "switchVideoOverlaySoundFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.EmptySoundFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.filters._SoundFilterAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.Events

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_MATTERS_ENTER", 
    "BATTLE_MATTERS_EXIT", 
    "BOB_ENTER", 
    "BOB_EXIT", 
    "MARATHON_ENTER", 
    "MARATHON_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.sounds.filters.SoundFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EMPTY", 
    "FILTERED_HANGAR", 
    "FORT_FILTER", 
    "HANGAR_OVERLAY", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "MARATHON_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEBattleMattersFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEBattleMattersFilter._getStartState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEBattleMattersFilter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEBattlePassFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEEventPageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.sounds.filters.WWISEEventPageFilter._getStartState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEEventPageFilter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.sounds.filters.WWISEFilteredHangarFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "stopView"
  ], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.WWISEFilteredHangarFilter.stopView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEFilteredHangarFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.sounds.filters.WWISEHangarOverlayFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.WWISEHangarTasksDailyFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.WWISEHangarTasksDailyFilter._getStartState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEHangarTasksDailyFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.WWISEHangarTasksFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getStopState"
  ], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.WWISEHangarTasksFilter._getStopState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEHangarTasksFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.WWISEHangarTasksMissionsFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.sounds.filters.WWISEHangarTasksMissionsFilter._getStartState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEHangarTasksMissionsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.sounds.filters.WWISEMarathonPageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStartState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEMarathonPageFilter._getStartState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEMarathonPageFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEMarathonPageFilter.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEMarathonPageFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.WWISEMarathonPageFilter.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters.WWISEMarathonPageFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._OFF_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}_off

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._ON_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}_on

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._SoundFilterAbstract

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "start", 
    "stop", 
    "stopView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._SoundFilterAbstract.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._SoundFilterAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._SoundFilterAbstract.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._SoundFilterAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._SoundFilterAbstract.stopView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._SoundFilterAbstract"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.sounds.filters._StateKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateKeeper__stateHoldersCounts", 
    "checkinHolder", 
    "checkoutHolder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._StateKeeper.checkinHolder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._StateKeeper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._StateKeeper.checkoutHolder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._StateKeeper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._WWISEStateAmbient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getStartState", 
    "_getStopState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.filters._SoundFilterAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._WWISEStateAmbient._getStartState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._WWISEStateAmbient._getStopState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._WWISEStateAmbient.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._WWISEStateAmbient.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._selectFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wwise)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._setState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateGroup, stateName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters._switchOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.get

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.getEmptyFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.filters.switchHangarFilteredFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.switchHangarOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.sounds.filters.switchVideoOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.sounds.filters.WWISEMarathonPageFilter - **INHERITS** -> gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEMarathonPageFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEMarathonPageFilter.start (Runtime class dictionary)
- gui.sounds.filters.WWISEMarathonPageFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEMarathonPageFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEMarathonPageFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEMarathonPageFilter.stop (Runtime class dictionary)
- gui.sounds.filters - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.sounds.filters.WWISEHangarOverlayFilter - **INHERITS** -> gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksFilter - **INHERITS** -> gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEHangarTasksFilter._getStopState (Runtime class dictionary)
- gui.sounds.filters.Events - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksMissionsFilter - **INHERITS** -> gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksMissionsFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEHangarTasksMissionsFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEBattlePassFilter - **INHERITS** -> gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksDailyFilter - **INHERITS** -> gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksDailyFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEHangarTasksDailyFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEFilteredHangarFilter - **INHERITS** -> gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEFilteredHangarFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEFilteredHangarFilter.stopView (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.filters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.filters.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.filters.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.filters.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.filters.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.filters.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.filters.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.sounds.filters.SoundFilters - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.WWISEBattleMattersFilter - **INHERITS** -> gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEBattleMattersFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEBattleMattersFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.WWISEEventPageFilter - **INHERITS** -> gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEEventPageFilter - **DECLARES_METHOD** -> gui.sounds.filters.WWISEEventPageFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.EmptySoundFilter - **INHERITS** -> gui.sounds.filters._SoundFilterAbstract (Runtime class __bases__)
- gui.sounds.filters.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters._WWISEStateAmbient - **INHERITS** -> gui.sounds.filters._SoundFilterAbstract (Runtime class __bases__)
- gui.sounds.filters._WWISEStateAmbient - **DECLARES_METHOD** -> gui.sounds.filters._WWISEStateAmbient.start (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient - **DECLARES_METHOD** -> gui.sounds.filters._WWISEStateAmbient.stop (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient - **DECLARES_METHOD** -> gui.sounds.filters._WWISEStateAmbient._getStartState (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient - **DECLARES_METHOD** -> gui.sounds.filters._WWISEStateAmbient._getStopState (Runtime class dictionary)
- gui.sounds.filters._SoundFilterAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.filters._SoundFilterAbstract - **DECLARES_METHOD** -> gui.sounds.filters._SoundFilterAbstract.start (Runtime class dictionary)
- gui.sounds.filters._SoundFilterAbstract - **DECLARES_METHOD** -> gui.sounds.filters._SoundFilterAbstract.stopView (Runtime class dictionary)
- gui.sounds.filters._SoundFilterAbstract - **DECLARES_METHOD** -> gui.sounds.filters._SoundFilterAbstract.stop (Runtime class dictionary)
- gui.sounds.filters._StateKeeper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.filters._StateKeeper - **DECLARES_METHOD** -> gui.sounds.filters._StateKeeper.checkoutHolder (Runtime class dictionary)
- gui.sounds.filters._StateKeeper - **DECLARES_METHOD** -> gui.sounds.filters._StateKeeper.checkinHolder (Runtime class dictionary)