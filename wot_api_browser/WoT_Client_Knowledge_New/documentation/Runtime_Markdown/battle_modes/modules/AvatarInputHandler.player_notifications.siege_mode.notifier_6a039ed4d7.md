# AvatarInputHandler.player_notifications.siege_mode.notifier

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.player_notifications.siege_mode.notifier
- **Objects:** 38
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.player_notifications.siege_mode.notifier

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Event", 
    "PillboxSiegeSoundNotifications", 
    "SiegeModeCameraShaker", 
    "SiegeModeNotifier", 
    "SiegeModeSoundNotifications", 
    "TurboshaftModeSoundNotifications", 
    "TwinGunModeSoundNotifications", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "hasVehicleDescrMechanic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.Event"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_PILLBOX_COMPONENT_NAME", 
    "onSiegeStateChanged"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SIEGE_CAMERA_IMPULSE", 
    "shake"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker.shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_, newState, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getSoundNotifications", 
    "construct", 
    "destroy", 
    "notifySiegeModeChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier._getSoundNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.notifySiegeModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MODE_TYPE", 
    "_SiegeModeSoundNotifications__clear", 
    "_SiegeModeSoundNotifications__onSiegeTimer", 
    "destroy", 
    "onSiegeStateChanged", 
    "stop"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MODE_TYPE", 
    "destroy", 
    "onSiegeStateChanged"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_MODE_TYPE", 
    "_TwinGunModeSoundNotifications__DEVICE", 
    "_TwinGunModeSoundNotifications__clear", 
    "_TwinGunModeSoundNotifications__isSwitchingStarted", 
    "_TwinGunModeSoundNotifications__isValidDevice", 
    "_TwinGunModeSoundNotifications__onVehicleStateUpdated", 
    "_TwinGunModeSoundNotifications__playGunDestroyedSound", 
    "_TwinGunModeSoundNotifications__sessionProvider", 
    "_TwinGunModeSoundNotifications__stopSound", 
    "_TwinGunModeSoundNotifications__updateDeviceState", 
    "_TwinGunModeSoundNotifications__updateRepairingDevice", 
    "destroy", 
    "onSiegeStateChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Entities and Components, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Entities and Components, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Entities and Components, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.notifier.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.player_notifications.siege_mode.notifier.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.player_notifications.siege_mode.notifier.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.notifySiegeModeChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier._getSoundNotifications (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.construct (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker.shake (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.Event - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.Event.clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState (Runtime class dictionary)