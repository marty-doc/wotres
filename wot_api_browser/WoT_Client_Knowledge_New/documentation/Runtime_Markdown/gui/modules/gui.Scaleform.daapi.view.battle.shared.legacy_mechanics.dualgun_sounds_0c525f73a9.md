# gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds
- **Objects:** 26
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "CallbackDelayer", 
    "ChargeSoundRTPCInterpolator", 
    "DualGunSoundEvents", 
    "DualGunSounds", 
    "WWISE", 
    "absolute_import", 
    "math_utils"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CANT_SHOOT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChargeSoundRTPCInterpolator__update", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator._ChargeSoundRTPCInterpolator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interpolationTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CHARGE_CANCEL", 
    "CHARGE_FAILED", 
    "CHARGE_FX", 
    "CHARGE_PRE", 
    "CHARGE_PROGRESS_STOP", 
    "CHARGE_SOUND_FX_LENGTH", 
    "CHARGE_STARTED", 
    "COOLDOWN_END", 
    "DAULGUN_RELOAD_SNIPER_SWITCH", 
    "NOT_ENOUGH_SHELLS", 
    "RTPC_CHARGE_PROGRESS", 
    "WEAPON_CHANGED", 
    "WEAPON_CHANGED_SOUND_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_DualGunSounds__runChangeWeaponSound", 
    "_DualGunSounds__runCooldownEndSound", 
    "_DualGunSounds__runFXSound", 
    "onChargeCanceled", 
    "onChargeReleased", 
    "onChargeStarted", 
    "onComponentDisposed", 
    "onCooldownEnd", 
    "onObserverSwitched", 
    "onPreChargeStarted", 
    "onWeaponChanged"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runChangeWeaponSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runCooldownEndSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runFXSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (canShoot, error, canMakeDualShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onCooldownEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onObserverSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onPreChargeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onWeaponChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSoundEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.enable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.disable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator._ChargeSoundRTPCInterpolator__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onPreChargeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runCooldownEndSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onCooldownEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runChangeWeaponSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onWeaponChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runFXSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onObserverSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeReleased (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeCanceled (Runtime class dictionary)