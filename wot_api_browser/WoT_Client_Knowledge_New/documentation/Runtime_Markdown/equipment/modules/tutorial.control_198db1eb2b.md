# tutorial.control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.control
- **Objects:** 34
- **Updated:** 2026-12-02 11:23:06

## Objects

### tutorial.control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CONDITION_TYPE", 
    "ContentQuery", 
    "ControlsFactory", 
    "EFFECT_TYPE_NAMES", 
    "LOG_ERROR", 
    "TutorialProxyHolder", 
    "Weaver", 
    "absolute_import", 
    "clearTutorialProxy", 
    "context", 
    "functional", 
    "g_tutorialWeaver", 
    "game_vars", 
    "getServerSettings", 
    "listener", 
    "setTutorialProxy", 
    "states", 
    "summary"
  ]
}

### tutorial.control.CONDITION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_RANGE", 
    "CLASS_CONDITION", 
    "COMPLEX", 
    "COMPONENT_ON_SCENE", 
    "CONDITION_AND", 
    "CONDITION_OR", 
    "CONNECTED_ITEM", 
    "CURRENT_SCENE", 
    "EFFECT_TRIGGERED", 
    "FIRST_CUSTOM", 
    "FLAG", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "GLOBAL_FLAG", 
    "SERVICE", 
    "VAR_COMPARE", 
    "VAR_DEFINED", 
    "VIEW_PRESENT", 
    "WINDOW_ON_SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.ContentQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getVar", 
    "invoke"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.ContentQuery.getVar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ContentQuery"
}

### tutorial.control.ContentQuery.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, content, varID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ContentQuery"
}

### tutorial.control.ControlsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "createBonuses", 
    "createContentQuery", 
    "createCustomFuncCondition", 
    "createFuncChapterCtx", 
    "createFuncEffect", 
    "createFuncEffects", 
    "createFuncScene", 
    "createSoundPlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.ControlsFactory.createBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

### tutorial.control.ControlsFactory.createContentQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

### tutorial.control.ControlsFactory.createCustomFuncCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

### tutorial.control.ControlsFactory.createFuncChapterCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

### tutorial.control.ControlsFactory.createFuncEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

**Additional Topics:** Visual Effects

### tutorial.control.ControlsFactory.createFuncEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

**Additional Topics:** Visual Effects

### tutorial.control.ControlsFactory.createFuncScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

### tutorial.control.ControlsFactory.createSoundPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.ControlsFactory"
}

**Additional Topics:** Sound and Audio

### tutorial.control.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.TutorialProxyHolder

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

### tutorial.control.TutorialProxyHolder._bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._ctrlFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.control.TutorialProxyHolder._funcChapterCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._funcScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._sound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

**Additional Topics:** Sound and Audio

### tutorial.control.Weaver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Weaver__pointcuts", 
    "addAspect", 
    "avoid", 
    "clear", 
    "findPointcut", 
    "weave"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.Weaver.addAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.Weaver"
}

### tutorial.control.Weaver.avoid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.Weaver"
}

### tutorial.control.Weaver.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.Weaver"
}

### tutorial.control.Weaver.findPointcut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointcut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.Weaver"
}

### tutorial.control.Weaver.weave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.Weaver"
}

### tutorial.control.clearTutorialProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.getServerSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### tutorial.control.setTutorialProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tutorial)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- tutorial.control - **IMPORTS** -> tutorial.control.functional (Runtime module namespace reference)
- tutorial.control - **IMPORTS** -> tutorial.control.states (Runtime module namespace reference)
- tutorial.control.ControlsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createBonuses (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createFuncChapterCtx (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createFuncScene (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createFuncEffects (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createSoundPlayer (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createFuncEffect (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createCustomFuncCondition (Runtime class dictionary)
- tutorial.control.ControlsFactory - **DECLARES_METHOD** -> tutorial.control.ControlsFactory.createContentQuery (Runtime class dictionary)
- tutorial.control.CONDITION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.Weaver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.Weaver - **DECLARES_METHOD** -> tutorial.control.Weaver.clear (Runtime class dictionary)
- tutorial.control.Weaver - **DECLARES_METHOD** -> tutorial.control.Weaver.findPointcut (Runtime class dictionary)
- tutorial.control.Weaver - **DECLARES_METHOD** -> tutorial.control.Weaver.addAspect (Runtime class dictionary)
- tutorial.control.Weaver - **DECLARES_METHOD** -> tutorial.control.Weaver.avoid (Runtime class dictionary)
- tutorial.control.Weaver - **DECLARES_METHOD** -> tutorial.control.Weaver.weave (Runtime class dictionary)
- tutorial.control.TutorialProxyHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.TutorialProxyHolder._gui (Runtime property descriptor)
- tutorial.control - **IMPORTS** -> tutorial.control.listener (Runtime module namespace reference)
- tutorial.control - **IMPORTS** -> tutorial.control.game_vars (Runtime module namespace reference)
- tutorial.control.ContentQuery - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.ContentQuery - **DECLARES_METHOD** -> tutorial.control.ContentQuery.getVar (Runtime class dictionary)
- tutorial.control.ContentQuery - **DECLARES_METHOD** -> tutorial.control.ContentQuery.invoke (Runtime class dictionary)
- tutorial.control - **IMPORTS** -> tutorial.control.summary (Runtime module namespace reference)
- tutorial.control - **IMPORTS** -> tutorial.control.context (Runtime module namespace reference)
- tutorial.control - **IMPORTS** -> BigWorld (Runtime module namespace reference)