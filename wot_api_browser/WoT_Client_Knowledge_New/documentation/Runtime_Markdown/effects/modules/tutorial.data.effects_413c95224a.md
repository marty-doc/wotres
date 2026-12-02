# tutorial.data.effects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/tutorial.data.effects
- **Objects:** 25
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.data.effects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/effects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EFFECT_TYPE", 
    "EFFECT_TYPE_NAMES", 
    "EffectsGroup", 
    "HasTargetEffect", 
    "HasTargetID", 
    "InvokeGuiCommand", 
    "PlayAnimationEffect", 
    "PlaySoundEffect", 
    "SetAllowedToFightEffect", 
    "SetGuiItemProperties", 
    "SimpleEffect", 
    "absolute_import", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.EFFECT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTIVATE", 
    "CLEAR_SCENE", 
    "CLOSE_HINT", 
    "CLOSE_VIEW", 
    "DEACTIVATE", 
    "EFFECTS_GROUP", 
    "FINISH_TRAINING", 
    "GLOBAL_ACTIVATE", 
    "GLOBAL_DEACTIVATE", 
    "GO_SCENE", 
    "INVOKE_GUI_CMD", 
    "LOAD_VIEW", 
    "PLAY_ANIMATION", 
    "PLAY_SOUND", 
    "REFUSE_TRAINING", 
    "REMOVE_ACTION", 
    "RUN_TRIGGER", 
    "SELECT_VEHICLE_IN_HANGAR", 
    "SET_ACTION", 
    "SET_ALLOWED_TO_FIGHT", 
    "SET_GUI_ITEM_CRITERIA", 
    "SET_GUI_ITEM_VIEW_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_VAR", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.EffectsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEffects"
  ], 
  "bases": [
    "tutorial.data.effects.SimpleEffect"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.EffectsGroup.getEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.EffectsGroup"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "getConditions", 
    "getType"
  ], 
  "bases": [
    "tutorial.data.has_id.HasTargetID"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetEffect.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.HasTargetEffect"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetEffect.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.HasTargetEffect"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetEffect.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.HasTargetEffect"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetID.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.HasTargetID"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.HasTargetID.setTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.HasTargetID"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.InvokeGuiCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getArgOverrides"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.InvokeGuiCommand.getArgOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.InvokeGuiCommand"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.PlayAnimationEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAnimType", 
    "needWaitForFinish"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### tutorial.data.effects.PlayAnimationEffect.getAnimType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.PlayAnimationEffect"
}

**Additional Topics:** Animation, Equipment and Consumables

### tutorial.data.effects.PlayAnimationEffect.needWaitForFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.PlayAnimationEffect"
}

**Additional Topics:** Animation, Equipment and Consumables

### tutorial.data.effects.PlaySoundEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getSoundEvent"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### tutorial.data.effects.PlaySoundEffect.getSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.PlaySoundEffect"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### tutorial.data.effects.SetAllowedToFightEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "tutorial.data.effects.SimpleEffect"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.SetAllowedToFightEffect.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.SetAllowedToFightEffect"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.SetGuiItemProperties

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getProps"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.SetGuiItemProperties.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.SetGuiItemProperties"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.SetGuiItemProperties.getProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.effects.SetGuiItemProperties"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.SimpleEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.effects.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- tutorial.data.effects.SimpleEffect - **INHERITS** -> tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.SetGuiItemProperties - **INHERITS** -> tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.SetGuiItemProperties - **DECLARES_METHOD** -> tutorial.data.effects.SetGuiItemProperties.getProps (Runtime class dictionary)
- tutorial.data.effects.SetGuiItemProperties - **DECLARES_METHOD** -> tutorial.data.effects.SetGuiItemProperties.clear (Runtime class dictionary)
- tutorial.data.effects.HasTargetID - **INHERITS** -> tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.effects.HasTargetID - **DECLARES_METHOD** -> tutorial.data.effects.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.effects.HasTargetID - **DECLARES_METHOD** -> tutorial.data.effects.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.effects.HasTargetEffect - **INHERITS** -> tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.effects.HasTargetEffect - **DECLARES_METHOD** -> tutorial.data.effects.HasTargetEffect.getConditions (Runtime class dictionary)
- tutorial.data.effects.HasTargetEffect - **DECLARES_METHOD** -> tutorial.data.effects.HasTargetEffect.clear (Runtime class dictionary)
- tutorial.data.effects.HasTargetEffect - **DECLARES_METHOD** -> tutorial.data.effects.HasTargetEffect.getType (Runtime class dictionary)
- tutorial.data.effects.PlayAnimationEffect - **INHERITS** -> tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.PlayAnimationEffect - **DECLARES_METHOD** -> tutorial.data.effects.PlayAnimationEffect.needWaitForFinish (Runtime class dictionary)
- tutorial.data.effects.PlayAnimationEffect - **DECLARES_METHOD** -> tutorial.data.effects.PlayAnimationEffect.getAnimType (Runtime class dictionary)
- tutorial.data.effects.SetAllowedToFightEffect - **INHERITS** -> tutorial.data.effects.SimpleEffect (Runtime class __bases__)
- tutorial.data.effects.SetAllowedToFightEffect - **DECLARES_METHOD** -> tutorial.data.effects.SetAllowedToFightEffect.getValue (Runtime class dictionary)
- tutorial.data.effects.PlaySoundEffect - **INHERITS** -> tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.PlaySoundEffect - **DECLARES_METHOD** -> tutorial.data.effects.PlaySoundEffect.getSoundEvent (Runtime class dictionary)
- tutorial.data.effects.EFFECT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.effects.InvokeGuiCommand - **INHERITS** -> tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.InvokeGuiCommand - **DECLARES_METHOD** -> tutorial.data.effects.InvokeGuiCommand.getArgOverrides (Runtime class dictionary)
- tutorial.data.effects.EffectsGroup - **INHERITS** -> tutorial.data.effects.SimpleEffect (Runtime class __bases__)
- tutorial.data.effects.EffectsGroup - **DECLARES_METHOD** -> tutorial.data.effects.EffectsGroup.getEffects (Runtime class dictionary)