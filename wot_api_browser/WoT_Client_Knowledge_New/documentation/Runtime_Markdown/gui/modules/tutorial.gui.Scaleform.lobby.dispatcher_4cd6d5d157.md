# tutorial.gui.Scaleform.lobby.dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/tutorial.gui.Scaleform.lobby.dispatcher
- **Objects:** 37
- **Updated:** 2026-12-02 11:23:09

## Objects

### tutorial.gui.Scaleform.lobby.dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/Scaleform/lobby/dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GUIDispatcher", 
    "LOG_ERROR", 
    "LOG_MEMORY", 
    "SfLobbyDispatcher", 
    "TutorialEvent", 
    "Waiting", 
    "absolute_import", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clearGUI", 
    "findGUI", 
    "refuseTraining", 
    "setDisabled", 
    "start", 
    "startTraining", 
    "stop", 
    "stopTraining"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.clearGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.findGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.refuseTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.setDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.startTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stopTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.LOG_MEMORY

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SfLobbyDispatcher__handleStartTraining", 
    "_SfLobbyDispatcher__handleStopTraining", 
    "start", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.GUIDispatcher"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStartTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStopTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent.getState (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.cancelCallback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isOpened (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.rollback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.show (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isResumeLocked (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.snapshort (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.close (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.hide (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getSuspendedWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.resume (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isSuspended (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isVisible (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.suspend (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaitingView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.Waiting._Waiting__getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.clearGUI (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.refuseTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.startTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.setDisabled (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.findGUI (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stopTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher - **INHERITS** -> tutorial.gui.GUIDispatcher (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStartTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStopTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.stop (Runtime class dictionary)