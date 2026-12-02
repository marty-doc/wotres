# AvatarInputHandler.player_notifications.siege_mode.sound_notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/AvatarInputHandler.player_notifications.siege_mode.sound_notifications
- **Objects:** 81
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "Component", 
    "DEVICE_STATE_DESTROYED", 
    "IBattleSessionProvider", 
    "PillboxSiegeSoundNotifications", 
    "SiegeModeNotificationsBase", 
    "SiegeModeSoundNotifications", 
    "SiegeStates", 
    "SoundGroups", 
    "SoundNotifications", 
    "TurboshaftModeSoundNotifications", 
    "TwinGunModeSoundNotifications", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "playTriggerSound", 
    "playUnavailableSound", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.DEVICE_STATE_DESTROYED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

destroyed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Battle Modes and Scenarios, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Social Features and Communication, Battle Logic, Battle Modes and Scenarios

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MODE_TYPE", 
    "getModeType", 
    "start", 
    "stop", 
    "vehicleID"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.getModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PAUSED", 
    "STARTED", 
    "STOPPED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MOVEMENT_LIMITED_OFF", 
    "MOVEMENT_LIMITED_ON", 
    "START_TO_BASE_MODE", 
    "START_TO_SIEGE_MODE", 
    "TRANSITION_TIMER", 
    "TWIN_GUN_SWITCH_START", 
    "TWIN_GUN_SWITCH_STOP", 
    "UI_TURBINE_MODE_OFF", 
    "UI_TURBINE_MODE_OFF_STOP", 
    "UI_TURBINE_MODE_ON", 
    "UI_TURBINE_MODE_ON_STOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_VIEW_STATE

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.playTriggerSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundStateChange)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.playUnavailableSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundStateChange)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SoundNotifications - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.getModeType (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.vehicleID (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.activate (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.deactivate (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **INHERITS** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState (Runtime class dictionary)