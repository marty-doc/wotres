# tutorial.control.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.control.states
- **Objects:** 47
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.control.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/control/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LOG_DEBUG", 
    "STATE_LEARNING", 
    "STATE_LOADING", 
    "STATE_NEXT_SCENE", 
    "STATE_RUN_EFFECTS", 
    "STATE_WAIT_SCENE", 
    "TutorialProxyHolder", 
    "TutorialStateLearning", 
    "TutorialStateLoading", 
    "TutorialStateNextScene", 
    "TutorialStateRunEffects", 
    "TutorialStateWaitScene", 
    "_TutorialState", 
    "_statesFactory", 
    "absolute_import", 
    "factory"
  ]
}

### tutorial.control.states.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.control.states.STATE_LEARNING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_LOADING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_NEXT_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_RUN_EFFECTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Visual Effects

### tutorial.control.states.STATE_WAIT_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.TutorialProxyHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_bonuses", 
    "_cache", 
    "_ctrlFactory", 
    "_data", 
    "_descriptor", 
    "_funcChapterCtx", 
    "_funcScene", 
    "_gui", 
    "_sound", 
    "_tutorial"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.states.TutorialProxyHolder._bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._ctrlFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.control.states.TutorialProxyHolder._funcChapterCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._funcScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._sound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

**Additional Topics:** Sound and Audio

### tutorial.control.states.TutorialStateLearning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "allowedToSwitch", 
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateLearning.allowedToSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateLearning"
}

### tutorial.control.states.TutorialStateLearning.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateLearning"
}

**Additional Topics:** Timers and Scheduling

### tutorial.control.states.TutorialStateLoading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateLoading.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateLoading"
}

**Additional Topics:** Timers and Scheduling

### tutorial.control.states.TutorialStateNextScene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TutorialStateNextScene__checkScene", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateNextScene._TutorialStateNextScene__checkScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateNextScene"
}

### tutorial.control.states.TutorialStateNextScene.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateNextScene"
}

**Additional Topics:** Damage and Destruction

### tutorial.control.states.TutorialStateNextScene.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateNextScene"
}

**Additional Topics:** Timers and Scheduling

### tutorial.control.states.TutorialStateRunEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TutorialStateRunEffects__clearCurrent", 
    "allowedToSwitch", 
    "destroy", 
    "setInput", 
    "tick", 
    "unlock"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.states.TutorialStateRunEffects._TutorialStateRunEffects__clearCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

**Additional Topics:** Visual Effects

### tutorial.control.states.TutorialStateRunEffects.allowedToSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

**Additional Topics:** Visual Effects

### tutorial.control.states.TutorialStateRunEffects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

**Additional Topics:** Damage and Destruction, Visual Effects

### tutorial.control.states.TutorialStateRunEffects.setInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

**Additional Topics:** Visual Effects, Controls and Input

### tutorial.control.states.TutorialStateRunEffects.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### tutorial.control.states.TutorialStateRunEffects.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

**Additional Topics:** Visual Effects

### tutorial.control.states.TutorialStateWaitScene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TutorialStateWaitScene__checkScene", 
    "allowedToSwitch", 
    "destroy", 
    "setInput", 
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateWaitScene._TutorialStateWaitScene__checkScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states.TutorialStateWaitScene.allowedToSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states.TutorialStateWaitScene.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

**Additional Topics:** Damage and Destruction

### tutorial.control.states.TutorialStateWaitScene.setInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

**Additional Topics:** Controls and Input

### tutorial.control.states.TutorialStateWaitScene.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

**Additional Topics:** Timers and Scheduling

### tutorial.control.states._TutorialState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_processEvent", 
    "allowedToSwitch", 
    "destroy", 
    "setInput", 
    "tick", 
    "unlock"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.states._TutorialState._processEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states._TutorialState"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### tutorial.control.states._TutorialState.allowedToSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states._TutorialState.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states._TutorialState"
}

**Additional Topics:** Damage and Destruction

### tutorial.control.states._TutorialState.setInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states._TutorialState"
}

**Additional Topics:** Controls and Input

### tutorial.control.states._TutorialState.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states._TutorialState"
}

**Additional Topics:** Timers and Scheduling

### tutorial.control.states._TutorialState.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states.factory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- tutorial.control.states.TutorialStateLearning - **INHERITS** -> tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateLearning - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateLearning.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states.TutorialStateLearning - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateLearning.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateNextScene - **INHERITS** -> tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateNextScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateNextScene._TutorialStateNextScene__checkScene (Runtime class dictionary)
- tutorial.control.states.TutorialStateNextScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateNextScene.destroy (Runtime class dictionary)
- tutorial.control.states.TutorialStateNextScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateNextScene.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects - **INHERITS** -> tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateRunEffects - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateRunEffects.unlock (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateRunEffects.setInput (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateRunEffects.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateRunEffects.destroy (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateRunEffects.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateRunEffects._TutorialStateRunEffects__clearCurrent (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene - **INHERITS** -> tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateWaitScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateWaitScene._TutorialStateWaitScene__checkScene (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateWaitScene.destroy (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateWaitScene.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateWaitScene.setInput (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateWaitScene.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateLoading - **INHERITS** -> tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateLoading - **DECLARES_METHOD** -> tutorial.control.states.TutorialStateLoading.tick (Runtime class dictionary)
- tutorial.control.states._TutorialState - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.states._TutorialState - **DECLARES_METHOD** -> tutorial.control.states._TutorialState.setInput (Runtime class dictionary)
- tutorial.control.states._TutorialState - **DECLARES_METHOD** -> tutorial.control.states._TutorialState._processEvent (Runtime class dictionary)
- tutorial.control.states._TutorialState - **DECLARES_METHOD** -> tutorial.control.states._TutorialState.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states._TutorialState - **DECLARES_METHOD** -> tutorial.control.states._TutorialState.destroy (Runtime class dictionary)
- tutorial.control.states._TutorialState - **DECLARES_METHOD** -> tutorial.control.states._TutorialState.tick (Runtime class dictionary)
- tutorial.control.states._TutorialState - **DECLARES_METHOD** -> tutorial.control.states._TutorialState.unlock (Runtime class dictionary)
- tutorial.control.states.TutorialProxyHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.states.TutorialProxyHolder._gui (Runtime property descriptor)