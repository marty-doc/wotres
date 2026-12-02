# last_stand.gui.scaleform.daapi.view.battle.indicators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.indicators
- **Objects:** 29
- **Updated:** 2026-12-02 11:21:19

## Objects

### last_stand.gui.scaleform.daapi.view.battle.indicators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/indicators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "LSDamageIndicator", 
    "LSSixthSenseIndicator", 
    "SixthSenseIndicator", 
    "_DamageIndicator", 
    "absolute_import", 
    "lsCreateDamageIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.HIT_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.LSDamageIndicator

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

### last_stand.gui.scaleform.daapi.view.battle.indicators.LSSixthSenseIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SixthSenseIndicator__onVehicleControlling", 
    "_SixthSenseIndicator__setBound", 
    "_SixthSenseIndicator__updateBinding", 
    "_dispose", 
    "_isSixthSenseEnabled", 
    "_populate", 
    "_sixthSense10sOriginalDispose", 
    "_sixthSense10sOriginalToggle", 
    "_sixthSenseToggle", 
    "getIndicatorTogglesByType", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shouldBind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._isSixthSenseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSenseToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, is_visible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator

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

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posX, posY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, hitData, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### last_stand.gui.scaleform.daapi.view.battle.indicators.lsCreateDamageIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.LSSixthSenseIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **INHERITS** -> gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSenseToggle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._isSixthSenseEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.LSDamageIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator (Runtime class __bases__)