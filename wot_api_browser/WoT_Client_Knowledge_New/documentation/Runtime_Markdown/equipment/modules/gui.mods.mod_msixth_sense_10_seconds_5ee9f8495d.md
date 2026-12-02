# gui.mods.mod_msixth_sense_10_seconds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mods.mod_msixth_sense_10_seconds
- **Objects:** 18
- **Updated:** 2026-12-02 11:14:43

## Objects

### gui.mods.mod_msixth_sense_10_seconds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_msixth_sense_10_seconds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "LAMP_DURATION", 
    "SixthSenseIndicator", 
    "_cancel_lamp_timer", 
    "_original_dispose", 
    "_original_toggle", 
    "new_sixth_sense_dispose", 
    "new_sixth_sense_toggle", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.LAMP_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator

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

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__setBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shouldBind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._isSixthSenseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSenseToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, is_visible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds._cancel_lamp_timer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (indicator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.mods.mod_msixth_sense_10_seconds._original_dispose

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds._original_toggle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.new_sixth_sense_dispose

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_msixth_sense_10_seconds.new_sixth_sense_toggle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, is_visible, force)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.mods.mod_msixth_sense_10_seconds - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **INHERITS** -> gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSenseToggle (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalDispose (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._populate (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._dispose (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__setBound (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalToggle (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__updateBinding (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator - **DECLARES_METHOD** -> gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._isSixthSenseEnabled (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds - **IMPORTS** -> BigWorld (Runtime module namespace reference)