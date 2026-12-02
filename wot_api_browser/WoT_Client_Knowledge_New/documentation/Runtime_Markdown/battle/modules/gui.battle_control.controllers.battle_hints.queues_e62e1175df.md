# gui.battle_control.controllers.battle_hints.queues

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.battle_hints.queues
- **Objects:** 58
- **Updated:** 2026-12-02 11:04:00

## Objects

### gui.battle_control.controllers.battle_hints.queues

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/battle_hints/queues.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleHint", 
    "BattleHintQueueParams", 
    "BattleHintsQueue", 
    "BattleHintsQueuesMgr", 
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "HIDE_ANIMATION_TIMEOUT", 
    "HIGHEST_PRIORITY", 
    "LOG_WARNING", 
    "QUEUE_HINTS_MAX_SIZE", 
    "SoundGroups", 
    "_hintLogger", 
    "_mgrLogger", 
    "absolute_import", 
    "condition", 
    "g_playerEvents", 
    "getLogger", 
    "getWithContext", 
    "partial", 
    "safeCancelCallback", 
    "time", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_component", 
    "_enqueueTime", 
    "_getLastDisplayTime", 
    "_history", 
    "_isOnCooldown", 
    "_maxPriorityOffset", 
    "_model", 
    "_params", 
    "_playSound", 
    "_startDisplayTime", 
    "canBeShown", 
    "cancelFadeOut", 
    "enqueued", 
    "getPriority", 
    "hide", 
    "isOutdated", 
    "minDisplayTimeLeft", 
    "minShowTime", 
    "model", 
    "params", 
    "setMaxPriority", 
    "show", 
    "showTime", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint._getLastDisplayTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint._isOnCooldown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint._playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.queues.BattleHint.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.enqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.isOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.minDisplayTimeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.minShowTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.queues.BattleHint.params

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.setMaxPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.showTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.unique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHint.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_hintClass", 
    "_maxSize", 
    "_name", 
    "_queueClass", 
    "_queueId", 
    "_withFadeOut", 
    "createHint", 
    "createQueue", 
    "queueId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.queueId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_delayerId", 
    "_displayed", 
    "_enabled", 
    "_fadeOutCallbackId", 
    "_hide", 
    "_logger", 
    "_maxSize", 
    "_onWaitingFadeOutTimeout", 
    "_queue", 
    "_restartDelayer", 
    "_selectNextHint", 
    "_show", 
    "_showNextHint", 
    "_startWaitingFadeOut", 
    "_stopDelayer", 
    "_stopWaitingFadeOut", 
    "_waitingForFadeOut", 
    "_withFadeOut", 
    "add", 
    "destroy", 
    "hide", 
    "ifEnabled", 
    "onFadeOutFinished", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._onWaitingFadeOutTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._restartDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._selectNextHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._showNextHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._startWaitingFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopWaitingFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._waitingForFadeOut

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.ifEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.onFadeOutFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_enabled", 
    "_queues", 
    "destroy", 
    "get", 
    "ifEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.ifEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BattleHints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.queues.HIDE_ANIMATION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.queues.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.queues.QUEUE_HINTS_MAX_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues._hintLogger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.queues._mgrLogger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.queues.condition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.battle_hints.queues.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.queues.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.battle_hints.queues.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.queues.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.battle_hints.queues.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

## Relationships

- gui.battle_control.controllers.battle_hints.queues.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues - **IMPORTS** -> time (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.queueId (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createQueue (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.queues - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.get (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.uniqueName (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.isOutdated (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.getPriority (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint._getLastDisplayTime (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.minDisplayTimeLeft (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.canBeShown (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.minShowTime (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint._playSound (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.unique (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint._isOnCooldown (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.hide (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.showTime (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.show (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.enqueued (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.setMaxPriority (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.params (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.model (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHint.cancelFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._startWaitingFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._onWaitingFadeOutTimeout (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.add (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.onFadeOutFinished (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._selectNextHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopWaitingFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopDelayer (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.hide (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._show (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._showNextHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.remove (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._restartDelayer (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._hide (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_PROPERTY** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._waitingForFadeOut (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.queues - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.queues - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.queues - **IMPORTS** -> BigWorld (Runtime module namespace reference)