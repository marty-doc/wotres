# gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components
- **Objects:** 50
- **Updated:** 2026-12-02 11:00:53

## Objects

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackPrecisePythonTimer", 
    "CallbackTruePythonTimer", 
    "PrecisePythonTimer", 
    "ReplayStatusNotificationContainer", 
    "StatusNotificationContainer", 
    "StatusNotificationsGroup", 
    "TimeSnapshotHandler", 
    "TimerSN", 
    "_ReplaySnapshotHandler", 
    "_logger", 
    "absolute_import", 
    "g_replayEvents", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallbackTruePythonTimer__timeLeft", 
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "clear", 
    "getTimeLeft"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PrecisePythonTimer__clearShort1stPeriodCb", 
    "_PrecisePythonTimer__interval", 
    "_PrecisePythonTimer__onShort1stPeriodFinished", 
    "_PrecisePythonTimer__short1stPeriodCbId", 
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.ReplayStatusNotificationContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationContainer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StatusNotificationContainer__onItemUpdated", 
    "destroy", 
    "getItemsData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer._StatusNotificationContainer__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.getItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GROUP_ITEM_ID", 
    "GROUP_VIEW_ITEM_ID", 
    "_StatusNotificationsGroup__onItemUpdated", 
    "destroy", 
    "getItemID", 
    "getVO", 
    "getViewTypeID", 
    "start", 
    "updateItems"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup._StatusNotificationsGroup__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "getCurrentTimeSnapshot", 
    "setTimeParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.getCurrentTimeSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.setTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimerSN__applySnapshot", 
    "_TimerSN__destroyHandler", 
    "_updateTimeParams", 
    "destroy", 
    "getVO", 
    "setTimeHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__applySnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__destroyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._updateTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.setTimeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ReplaySnapshotHandler__destroyTicker", 
    "_ReplaySnapshotHandler__onReplayPaused", 
    "_ReplaySnapshotHandler__onTickerFinished", 
    "_ReplaySnapshotHandler__onTickerTick", 
    "_ReplaySnapshotHandler__restartTicker", 
    "destroy", 
    "setTimeParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__destroyTicker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__restartTicker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.setTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._logger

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__destroyTicker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__restartTicker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.getCurrentTimeSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.getItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer._StatusNotificationContainer__onItemUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.ReplayStatusNotificationContainer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.updateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup._StatusNotificationsGroup__onItemUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__destroyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.setTimeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__applySnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._updateTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.destroy (Runtime class dictionary)