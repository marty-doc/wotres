# tutorial.gui.impl.effects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/tutorial.gui.impl.effects
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.gui.impl.effects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/impl/effects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EnabledEffectModel", 
    "Factory", 
    "IEffectsFactory", 
    "TUTORIAL_EFFECT_TYPES", 
    "VisibleEffectModel", 
    "_logger", 
    "absolute_import", 
    "getFactory", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.EnabledEffectModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getEnabled", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.EnabledEffectModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.EnabledEffectModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.EnabledEffectModel.getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.EnabledEffectModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.EnabledEffectModel.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.EnabledEffectModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.Factory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Factory__effectsMap", 
    "_Factory__updateEnabledEffect", 
    "_Factory__updateVisibleEffect", 
    "_Factory__updatersMap", 
    "createEffect", 
    "updateEffect"
  ], 
  "bases": [
    "tutorial.gui.impl.effects.IEffectsFactory"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.Factory._Factory__updateEnabledEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (effect, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.Factory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.Factory._Factory__updateVisibleEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (effect, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.Factory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.Factory.createEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.Factory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.Factory.updateEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.Factory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.IEffectsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "createEffect", 
    "updateEffect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.IEffectsFactory.createEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.IEffectsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.IEffectsFactory.updateEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.IEffectsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.TUTORIAL_EFFECT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DISPLAY", 
    "ENABLED", 
    "HINT", 
    "OVERLAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.VisibleEffectModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVisible", 
    "setVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.VisibleEffectModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.VisibleEffectModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.VisibleEffectModel.getVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.VisibleEffectModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects.VisibleEffectModel.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.impl.effects.VisibleEffectModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### tutorial.gui.impl.effects._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### tutorial.gui.impl.effects.getFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- tutorial.gui.impl.effects - **IMPORTS** -> logging (Runtime module namespace reference)
- tutorial.gui.impl.effects.EnabledEffectModel - **INHERITS** -> gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel (Runtime class __bases__)
- tutorial.gui.impl.effects.EnabledEffectModel - **DECLARES_METHOD** -> tutorial.gui.impl.effects.EnabledEffectModel.setEnabled (Runtime class dictionary)
- tutorial.gui.impl.effects.EnabledEffectModel - **DECLARES_METHOD** -> tutorial.gui.impl.effects.EnabledEffectModel.getEnabled (Runtime class dictionary)
- tutorial.gui.impl.effects.EnabledEffectModel - **DECLARES_METHOD** -> tutorial.gui.impl.effects.EnabledEffectModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.effects.VisibleEffectModel - **INHERITS** -> gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel (Runtime class __bases__)
- tutorial.gui.impl.effects.VisibleEffectModel - **DECLARES_METHOD** -> tutorial.gui.impl.effects.VisibleEffectModel.getVisible (Runtime class dictionary)
- tutorial.gui.impl.effects.VisibleEffectModel - **DECLARES_METHOD** -> tutorial.gui.impl.effects.VisibleEffectModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.effects.VisibleEffectModel - **DECLARES_METHOD** -> tutorial.gui.impl.effects.VisibleEffectModel.setVisible (Runtime class dictionary)
- tutorial.gui.impl.effects - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.impl.effects.TUTORIAL_EFFECT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.effects.Factory - **INHERITS** -> tutorial.gui.impl.effects.IEffectsFactory (Runtime class __bases__)
- tutorial.gui.impl.effects.Factory - **DECLARES_METHOD** -> tutorial.gui.impl.effects.Factory._Factory__updateVisibleEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory - **DECLARES_METHOD** -> tutorial.gui.impl.effects.Factory._Factory__updateEnabledEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory - **DECLARES_METHOD** -> tutorial.gui.impl.effects.Factory.updateEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory - **DECLARES_METHOD** -> tutorial.gui.impl.effects.Factory.createEffect (Runtime class dictionary)
- tutorial.gui.impl.effects - **IMPORTS** -> typing (Runtime module namespace reference)
- tutorial.gui.impl.effects.IEffectsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.effects.IEffectsFactory - **DECLARES_METHOD** -> tutorial.gui.impl.effects.IEffectsFactory.createEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.IEffectsFactory - **DECLARES_METHOD** -> tutorial.gui.impl.effects.IEffectsFactory.updateEffect (Runtime class dictionary)