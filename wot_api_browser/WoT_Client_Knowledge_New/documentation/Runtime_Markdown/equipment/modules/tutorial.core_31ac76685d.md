# tutorial.core

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.core
- **Objects:** 65
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.core

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/core.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "GlobalStorage", 
    "INITIAL_FLAG", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Tutorial", 
    "absolute_import", 
    "clearTutorialProxy", 
    "createTutorialElement", 
    "doc_loader", 
    "g_tutorialWeaver", 
    "partial", 
    "setTutorialProxy", 
    "states", 
    "summary", 
    "weakref"
  ]
}

### tutorial.core.GlobalStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.core.GlobalStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attribute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.onSetValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.GlobalStorage.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.GlobalStorage"
}

### tutorial.core.INITIAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAPTER_RESOLVED", 
    "GUI_LOADED", 
    "INITIALIZED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.core.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.core.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.core.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.core.Tutorial

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_Tutorial__clearNewStateImmediateTickCallback", 
    "_Tutorial__newStateImmediateTick", 
    "_Tutorial__onGUIInput", 
    "_Tutorial__onGUILoaded", 
    "_Tutorial__onItemFound", 
    "_Tutorial__onItemLost", 
    "_Tutorial__onPageChanging", 
    "_Tutorial__onViewDisposed", 
    "_Tutorial__onViewLoaded", 
    "_Tutorial__resolveInitialChapter", 
    "_Tutorial__tick", 
    "_Tutorial__timeLoop", 
    "_Tutorial__tryRunFirstState", 
    "evaluateState", 
    "getBonuses", 
    "getCache", 
    "getChapterData", 
    "getChapterFunctionalContext", 
    "getControlsFactory", 
    "getDescriptor", 
    "getFirstElementOfTop", 
    "getFlags", 
    "getFunctionalScene", 
    "getGUIProxy", 
    "getID", 
    "getNextScene", 
    "getSettings", 
    "getSoundPlayer", 
    "getVars", 
    "goToNextChapter", 
    "invalidateFlags", 
    "isAllowedToFight", 
    "isEffectTriggered", 
    "isStopped", 
    "loadCurrentChapter", 
    "refuse", 
    "reload", 
    "removeEffectsInQueue", 
    "restart", 
    "run", 
    "setEffectTriggered", 
    "setFunctionalScene", 
    "setState", 
    "startBattle", 
    "stop", 
    "storeEffectsInQueue", 
    "unlockState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.core.Tutorial._Tutorial__clearNewStateImmediateTickCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### tutorial.core.Tutorial._Tutorial__newStateImmediateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentStateTick)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Timers and Scheduling

### tutorial.core.Tutorial._Tutorial__onGUIInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Controls and Input

### tutorial.core.Tutorial._Tutorial__onGUILoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onItemFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onItemLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onPageChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** User Interface

### tutorial.core.Tutorial._Tutorial__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** User Interface

### tutorial.core.Tutorial._Tutorial__resolveInitialChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Timers and Scheduling

### tutorial.core.Tutorial._Tutorial__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial._Tutorial__tryRunFirstState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextFlag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.evaluateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getChapterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getChapterFunctionalContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Localization and Text

### tutorial.core.Tutorial.getControlsFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.core.Tutorial.getFirstElementOfTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getFunctionalScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getGUIProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getNextScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.core.Tutorial.getSoundPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Sound and Audio

### tutorial.core.Tutorial.getVars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.goToNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.invalidateFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Security and Validation

### tutorial.core.Tutorial.isAllowedToFight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.isEffectTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Visual Effects

### tutorial.core.Tutorial.isStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.loadCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.removeEffectsInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Visual Effects, Matchmaker and Matchmaking

### tutorial.core.Tutorial.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispatcher, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispatcher, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.setEffectTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Visual Effects

### tutorial.core.Tutorial.setFunctionalScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.startBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Battle Logic

### tutorial.core.Tutorial.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.Tutorial.storeEffectsInQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

**Additional Topics:** Visual Effects, Matchmaker and Matchmaking, Store and Purchases

### tutorial.core.Tutorial.unlockState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.core.Tutorial"
}

### tutorial.core.clearTutorialProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.core.createTutorialElement

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.core.partial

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

### tutorial.core.setTutorialProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tutorial)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- tutorial.core - **IMPORTS** -> tutorial.control.states (Runtime module namespace reference)
- tutorial.core.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.core.INITIAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.core - **IMPORTS** -> tutorial.control.summary (Runtime module namespace reference)
- tutorial.core - **IMPORTS** -> weakref (Runtime module namespace reference)
- tutorial.core.Tutorial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.loadCurrentChapter (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getVars (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getID (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getChapterData (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.unlockState (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.refuse (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.setState (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__clearNewStateImmediateTickCallback (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getDescriptor (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__tick (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.isAllowedToFight (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onGUILoaded (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onItemFound (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getFunctionalScene (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.removeEffectsInQueue (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.isStopped (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getChapterFunctionalContext (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__tryRunFirstState (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.startBattle (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getControlsFactory (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onViewDisposed (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getFirstElementOfTop (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onPageChanging (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onItemLost (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.run (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onGUIInput (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__onViewLoaded (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.stop (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getNextScene (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getSettings (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.goToNextChapter (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getGUIProxy (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getCache (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getBonuses (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__timeLoop (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.restart (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.setEffectTriggered (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__resolveInitialChapter (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.reload (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getSoundPlayer (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.isEffectTriggered (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial._Tutorial__newStateImmediateTick (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.evaluateState (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.setFunctionalScene (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.storeEffectsInQueue (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.invalidateFlags (Runtime class dictionary)
- tutorial.core.Tutorial - **DECLARES_METHOD** -> tutorial.core.Tutorial.getFlags (Runtime class dictionary)
- tutorial.core - **IMPORTS** -> tutorial.doc_loader (Runtime module namespace reference)
- tutorial.core.GlobalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.all (Runtime class dictionary)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.value (Runtime class dictionary)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.onSetValue (Runtime class dictionary)
- tutorial.core.GlobalStorage - **DECLARES_METHOD** -> tutorial.core.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.core - **IMPORTS** -> Event (Runtime module namespace reference)
- tutorial.core - **IMPORTS** -> BigWorld (Runtime module namespace reference)