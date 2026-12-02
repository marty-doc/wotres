# gui.battle_control.controllers.consumables.opt_device_sound_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.controllers.consumables.opt_device_sound_ctrl
- **Objects:** 25
- **Updated:** 2026-12-02 11:04:02

## Objects

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "OptDeviceSoundController", 
    "SoundGroups", 
    "VEHICLE_VIEW_STATE", 
    "_INIT_OPT_DEVICE_EVENTS", 
    "_ImprovedRadioCommunicationEvent", 
    "_SchedulerToolboxSoundEvent", 
    "absolute_import", 
    "partial"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_OptDeviceSoundController__playStopSoundEvents", 
    "_OptDeviceSoundController__playerOptDevices", 
    "_OptDeviceSoundController__radioCommunicationHelper", 
    "_OptDeviceSoundController__schedulerToolbox", 
    "_OptDeviceSoundController__stopSoundEvents", 
    "_OptDeviceSoundController__updateDeviceState", 
    "_OptDeviceSoundController__updateRepairingDevice", 
    "_OptDeviceSoundController__vehicleStateUpdatedHandlers", 
    "clear", 
    "initDevices", 
    "needGunRammerEffect", 
    "onVehicleDetected", 
    "playEnemySightedEffect", 
    "playLightbulbEffect", 
    "startVehicleVisual", 
    "vehicleStateUpdated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__playStopSoundEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateRepairingDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, progress, secondsLeft, isLimited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.initDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, devices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.needGunRammerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.onVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feedback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playEnemySightedEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playLightbulbEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, isImmediate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.vehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TIME_DELTA", 
    "clear", 
    "setSpotted", 
    "startVehicleVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.setSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, isImmediate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent"
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PLANNING_DELTA", 
    "_SchedulerToolboxSoundEvent__onPlay", 
    "clear", 
    "delete", 
    "isPlanned", 
    "playAfterSecond"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent._SchedulerToolboxSoundEvent__onPlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent"
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent"
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent"
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.isPlanned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent"
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.playAfterSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, second)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent"
}

**Additional Topics:** Sound and Audio

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.partial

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

## Relationships

- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.setSpotted (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateRepairingDevice (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playEnemySightedEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.initDevices (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.onVehicleDetected (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateDeviceState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.vehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.needGunRammerEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__playStopSoundEvents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playLightbulbEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.isPlanned (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.playAfterSecond (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent._SchedulerToolboxSoundEvent__onPlay (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.delete (Runtime class dictionary)