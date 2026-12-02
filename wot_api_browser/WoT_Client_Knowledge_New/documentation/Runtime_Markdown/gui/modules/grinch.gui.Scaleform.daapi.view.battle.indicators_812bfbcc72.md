# grinch.gui.Scaleform.daapi.view.battle.indicators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.indicators
- **Objects:** 17
- **Updated:** 2026-12-02 11:00:15

## Objects

### grinch.gui.Scaleform.daapi.view.battle.indicators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/indicators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GrinchDamageIndicator", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "_DamageIndicator", 
    "absolute_import", 
    "grinchCreateDamageIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.indicators.GrinchDamageIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_DAMAGE_INDICATOR_SWF"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.indicators.HIT_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_BEGIN_ANIMATION_DURATION", 
    "_BEGIN_ANIMATION_FRAMES", 
    "_DAMAGE_INDICATOR_ANIMATION_DURATION", 
    "_DAMAGE_INDICATOR_COMPONENT", 
    "_DAMAGE_INDICATOR_FRAME_RATE", 
    "_DAMAGE_INDICATOR_MC_NAME", 
    "_DAMAGE_INDICATOR_SWF", 
    "_DAMAGE_INDICATOR_SWF_SIZE", 
    "_DAMAGE_INDICATOR_TOTAL_FRAMES", 
    "_DEFAULT_DAMAGE_INDICATOR_TYPE", 
    "_DamageIndicator__onCrosshairPositionChanged", 
    "_DamageIndicator__onCrosshairViewChanged", 
    "_DamageIndicator__setMarkersScale", 
    "_DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod", 
    "_getIndicatorType", 
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "sessionProvider", 
    "settingsCore", 
    "showHitDirection"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
    "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posX, posY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, hitData, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### grinch.gui.Scaleform.daapi.view.battle.indicators.grinchCreateDamageIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators.GrinchDamageIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator (Runtime class __bases__)