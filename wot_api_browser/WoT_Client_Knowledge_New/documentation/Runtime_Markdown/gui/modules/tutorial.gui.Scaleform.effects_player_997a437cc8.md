# tutorial.gui.Scaleform.effects_player

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/tutorial.gui.Scaleform.effects_player
- **Objects:** 53
- **Updated:** 2026-12-02 11:23:09

## Objects

### tutorial.gui.Scaleform.effects_player

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/Scaleform/effects_player.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ApplicationEffect", 
    "EffectsPlayer", 
    "GUIEffect", 
    "GUIEffectScope", 
    "GuiEventType", 
    "ITutorialLoader", 
    "SetCriteriaEffect", 
    "SetTriggerEffect", 
    "ShowChainHint", 
    "ShowOnceOnlyHint", 
    "TUTORIAL_TRIGGER_TYPES", 
    "_ACTION_TO_TRIGGER_TYPE", 
    "_GUI_EVENT_TO_TRIGGER_TYPE", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ApplicationEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ApplicationEffect__tutorialLoader", 
    "_app", 
    "_getContainer", 
    "_getTutorialLayout", 
    "clear", 
    "setApplication"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.GUIEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ApplicationEffect._getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ApplicationEffect._getTutorialLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ApplicationEffect.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ApplicationEffect.setApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_effects", 
    "cancel", 
    "clear", 
    "filterByName", 
    "isStillRunning", 
    "iterEffects", 
    "play", 
    "stop", 
    "stopAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType, scopeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.filterByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.iterEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.stopAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "cancel", 
    "clear", 
    "isStillRunning", 
    "play", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffect.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType, scopeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffect.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffect.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffect.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GUIEffectScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPONENT", 
    "SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.GuiEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CLICK", 
    "CLICK_OUTSIDE", 
    "DISABLE", 
    "ENABLE", 
    "ENABLED_CHANGE", 
    "ESC", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.effects_player.ITutorialLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.SetCriteriaEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "play"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.SetCriteriaEffect.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.SetCriteriaEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.SetTriggerEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_triggersByItem", 
    "play", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.SetTriggerEffect.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.SetTriggerEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.SetTriggerEffect.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.SetTriggerEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowChainHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_hintsDict", 
    "cancel", 
    "isStillRunning", 
    "play", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowChainHint.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType, scopeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowChainHint.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowChainHint.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowChainHint.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "stop"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ShowChainHint"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.TUTORIAL_TRIGGER_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player._logger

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

**Additional Topics:** Visual Effects, Equipment and Consumables, Logging and Diagnostics

### tutorial.gui.Scaleform.effects_player.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.effects_player.defaultdict"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.effects_player.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.gui.Scaleform.effects_player.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- tutorial.gui.Scaleform.effects_player.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.defaultdict - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.defaultdict.copy (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect - **INHERITS** -> tutorial.gui.Scaleform.effects_player.GUIEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect._getContainer (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect._getTutorialLayout (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect.setApplication (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint - **INHERITS** -> tutorial.gui.Scaleform.effects_player.ShowChainHint (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GuiEventType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ShowChainHint - **INHERITS** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ShowChainHint - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ShowChainHint.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ShowChainHint.isStillRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ShowChainHint.cancel (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ShowChainHint.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.run (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.TUTORIAL_TRIGGER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.SetCriteriaEffect - **INHERITS** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.SetCriteriaEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.SetCriteriaEffect.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player - **IMPORTS** -> logging (Runtime module namespace reference)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.cancel (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.iterEffects (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.filterByName (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.stopAll (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.EffectsPlayer.isStillRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffectScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.Scaleform.effects_player.GUIEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.GUIEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.GUIEffect.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.GUIEffect.isStillRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.GUIEffect.cancel (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.GUIEffect.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.GUIEffect.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.SetTriggerEffect - **INHERITS** -> tutorial.gui.Scaleform.effects_player.ApplicationEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.SetTriggerEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.SetTriggerEffect.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.SetTriggerEffect - **DECLARES_METHOD** -> tutorial.gui.Scaleform.effects_player.SetTriggerEffect.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)