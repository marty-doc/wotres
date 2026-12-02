# last_stand.gui.prb_control.entities.pre_queue.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.pre_queue.scheduler
- **Objects:** 35
- **Updated:** 2026-12-02 11:21:12

## Objects

### last_stand.gui.prb_control.entities.pre_queue.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseScheduler", 
    "ILSController", 
    "LastStandBattleScheduler", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "nextTick"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LastStandBattleScheduler__onEventDisabled", 
    "_LastStandBattleScheduler__onSettingsUpdate", 
    "_doLeave", 
    "_showRandomHangar", 
    "fini", 
    "init", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._showRandomHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### last_stand.gui.prb_control.entities.pre_queue.scheduler.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

## Relationships

- last_stand.gui.prb_control.entities.pre_queue.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._showRandomHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)