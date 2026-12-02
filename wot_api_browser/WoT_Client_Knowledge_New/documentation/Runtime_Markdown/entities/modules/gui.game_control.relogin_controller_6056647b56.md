# gui.game_control.relogin_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.relogin_controller
- **Objects:** 24
- **Updated:** 2026-12-02 11:05:28

## Objects

### gui.game_control.relogin_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/relogin_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IReloginController", 
    "IStatisticsCollector", 
    "ReloginController", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IReloginController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.relogin_controller.IReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.relogin_controller.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.relogin_controller.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.ReloginController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReloginController__clearReloginChain", 
    "_ReloginController__onReloginStopped", 
    "doRelogin", 
    "fini", 
    "isActive", 
    "statsCollector"
  ], 
  "bases": [
    "skeletons.gui.game_control.IReloginController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.ReloginController._ReloginController__clearReloginChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.ReloginController._ReloginController__onReloginStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.ReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.ReloginController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller.ReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.relogin_controller._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.game_control.relogin_controller.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.reset (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.stop (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.game_control.relogin_controller.IStatisticsCollector.update (Runtime property descriptor)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.fini (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.start (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.init (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.game_control.relogin_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.relogin_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.relogin_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.relogin_controller.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.relogin_controller.IReloginController - **DECLARES_METHOD** -> gui.game_control.relogin_controller.IReloginController.doRelogin (Runtime class dictionary)
- gui.game_control.relogin_controller.IReloginController - **DECLARES_PROPERTY** -> gui.game_control.relogin_controller.IReloginController.isActive (Runtime property descriptor)
- gui.game_control.relogin_controller.ReloginController - **INHERITS** -> skeletons.gui.game_control.IReloginController (Runtime class __bases__)
- gui.game_control.relogin_controller.ReloginController - **DECLARES_METHOD** -> gui.game_control.relogin_controller.ReloginController._ReloginController__onReloginStopped (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController - **DECLARES_METHOD** -> gui.game_control.relogin_controller.ReloginController._ReloginController__clearReloginChain (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController - **DECLARES_METHOD** -> gui.game_control.relogin_controller.ReloginController.fini (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController - **DECLARES_METHOD** -> gui.game_control.relogin_controller.ReloginController.doRelogin (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController - **DECLARES_PROPERTY** -> gui.game_control.relogin_controller.ReloginController.isActive (Runtime property descriptor)