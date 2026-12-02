# gui.prb_control.entities.mapbox.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.scheduler
- **Objects:** 33
- **Updated:** 2026-12-02 11:15:25

## Objects

### gui.prb_control.entities.mapbox.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseScheduler", 
    "IMapboxController", 
    "MapboxScheduler", 
    "PrimeTimeStatus", 
    "R", 
    "SystemMessages", 
    "backport", 
    "dependency", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.BaseScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxScheduler__mapboxController", 
    "_MapboxScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler._MapboxScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.MapboxScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.MapboxScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.MapboxScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Timers and Scheduling

### gui.prb_control.entities.mapbox.scheduler.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

## Relationships

- gui.prb_control.entities.mapbox.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.scheduler.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.MapboxScheduler._MapboxScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.scheduler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.scheduler.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)