# fun_random.gui.prb_control.entities.pre_queue.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.pre_queue.scheduler
- **Objects:** 60
- **Updated:** 2026-12-02 10:59:50

## Objects

### fun_random.gui.prb_control.entities.pre_queue.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunRandomScheduler", 
    "FunSubModesWatcher", 
    "PeriodicScheduler", 
    "UNKNOWN_EVENT_ID", 
    "absolute_import", 
    "backport", 
    "hasDesiredSubMode", 
    "hasSpecifiedSubMode"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FunRandomScheduler__getDesiredSubModeID", 
    "_FunRandomScheduler__getSubModeName", 
    "_FunRandomScheduler__onDesiredSubSelection", 
    "_FunRandomScheduler__onDesiredSubUpdate", 
    "_checkEventEnding", 
    "_getController", 
    "_getMessageParams", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__getSubModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._checkEventEnding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._getMessageParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._hasConfiguredNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Social Features and Communication

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._isEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PeriodicScheduler__show", 
    "_checkControllerLeave", 
    "_checkEventEnding", 
    "_checkLeave", 
    "_doLeave", 
    "_getController", 
    "_getMessageParams", 
    "_getPrimeTimeStatus", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_initScheduler", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening", 
    "_updateScheduler", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._PeriodicScheduler__show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._checkControllerLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._checkEventEnding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Events and Handlers, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._checkLeave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getMessageParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._hasConfiguredNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._initScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._isEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Events and Handlers, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._updateScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.scheduler.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.pre_queue.scheduler.hasSpecifiedSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

## Relationships

- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getPrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._checkLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._isEventEnded (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._updateScheduler (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._checkControllerLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._checkEventEnding (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._hasConfiguredNotification (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._startListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._initScheduler (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._stopListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._doLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._getMessageParams (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.PeriodicScheduler._PeriodicScheduler__show (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **INHERITS** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubUpdate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._startListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubSelection (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._FunRandomScheduler__getSubModeName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._isEventEnded (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._stopListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._getResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._checkEventEnding (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._getMessageParams (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler._hasConfiguredNotification (Runtime class dictionary)