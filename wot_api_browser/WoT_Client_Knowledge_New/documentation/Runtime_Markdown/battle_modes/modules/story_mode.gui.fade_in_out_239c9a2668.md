# story_mode.gui.fade_in_out

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.fade_in_out
- **Objects:** 24
- **Updated:** 2026-12-02 11:22:53

## Objects

### story_mode.gui.fade_in_out

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/fade_in_out.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "CloseConfirmatorsHelper", 
    "IStoryModeFadingController", 
    "UseFading", 
    "UseHeaderNavigationImpossible", 
    "UseStoryModeFading", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "forwardAsFuture", 
    "logging", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_CloseConfirmatorsHelper__closeConfirmator", 
    "_CloseConfirmatorsHelper__confirmEvent", 
    "_CloseConfirmatorsHelper__confirmHeaderNavigation", 
    "_CloseConfirmatorsHelper__confirmPlatoonCreation", 
    "_addPlatoonCreationConfirmator", 
    "_deletePlatoonCreationConfirmator", 
    "_lobbyContext", 
    "getRestrictedEvents", 
    "getRestrictedGuiImplViews", 
    "getRestrictedSfViews", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedGuiImplViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedSfViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, closeConfirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.IStoryModeFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.IStoryModeFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.IStoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.IStoryModeFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.fade_in_out.IStoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.UseFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.UseHeaderNavigationImpossible

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.UseStoryModeFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out._logger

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

### story_mode.gui.fade_in_out.forwardAsFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.fade_in_out.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper._addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper.stop (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedGuiImplViews (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper.start (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- story_mode.gui.fade_in_out.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- story_mode.gui.fade_in_out.UseHeaderNavigationImpossible - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.fade_in_out - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.fade_in_out - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.fade_in_out.UseStoryModeFading - **INHERITS** -> gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.fade_in_out - **IMPORTS** -> logging (Runtime module namespace reference)
- story_mode.gui.fade_in_out.UseFading - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.fade_in_out.IStoryModeFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.fade_in_out.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.fade_in_out.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.fade_in_out.IStoryModeFadingController.show (Runtime class dictionary)