# StationaryReloadController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/StationaryReloadController
- **Objects:** 128
- **Updated:** 2026-12-02 10:57:06

## Objects

### StationaryReloadController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/StationaryReloadController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "DefaultComponentAmmoState", 
    "GUN_LOCK_REASONS", 
    "IBattleSessionProvider", 
    "IGunMechanicComponent", 
    "IMechanicCommandsComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "ReprInjector", 
    "STATIONARY_RELOAD_STATE", 
    "StationaryReloadAmmoState", 
    "StationaryReloadController", 
    "StationaryReloadModeState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "dependency", 
    "eventHandler", 
    "math", 
    "messageArgs", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.AmmoShootPossibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.AmmoShootPossibility._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.AmmoShootPossibility"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### StationaryReloadController.BATTLE_CHAT_COMMAND_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### StationaryReloadController.DefaultComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### StationaryReloadController.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### StationaryReloadController.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### StationaryReloadController.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.GUN_LOCK_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEATH_ZONE", 
    "NONE", 
    "OVERTURN", 
    "TELEPORTING", 
    "TURRET_ROTATOR_DESTROYED", 
    "UNDER_PRESSURE", 
    "UNDER_WATER"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### StationaryReloadController.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### StationaryReloadController.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### StationaryReloadController.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### StationaryReloadController.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### StationaryReloadController.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### StationaryReloadController.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### StationaryReloadController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### StationaryReloadController.IGunMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.IMechanicCommandsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### StationaryReloadController.IMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.IMechanicStatesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### StationaryReloadController.IMechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StationaryReloadController.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.STATIONARY_RELOAD_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.STATIONARY_RELOAD_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.STATIONARY_RELOAD_STATE"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_StationaryReloadAmmoState__sessionProvider", 
    "fromComponentStatus", 
    "getShootPossibility", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryBaseTime", 
    "stationaryReloadState", 
    "stationaryTimeLeft"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StationaryReloadController.StationaryReloadAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState.stationaryBaseTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState.stationaryReloadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadAmmoState.stationaryTimeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_AMMO_STATE", 
    "DEFAULT_MODE_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getAmmoState", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### StationaryReloadController.StationaryReloadController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### StationaryReloadController.StationaryReloadController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StationaryReloadController.StationaryReloadController.getAmmoState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### StationaryReloadController.StationaryReloadController.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StationaryReloadController.StationaryReloadController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.StationaryReloadController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StationaryReloadController.StationaryReloadModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "sequenceTimeLeft"
  ], 
  "bases": [
    "StationaryReloadController.StationaryReloadModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### StationaryReloadController.StationaryReloadModeState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### StationaryReloadController.StationaryReloadModeState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.StationaryReloadModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### StationaryReloadController.StationaryReloadModeState.sequenceTimeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### StationaryReloadController.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### StationaryReloadController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StationaryReloadController.VehicleMechanicCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StationaryReloadController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "StationaryReloadController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StationaryReloadController.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StationaryReloadController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StationaryReloadController.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, Vehicles

### StationaryReloadController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StationaryReloadController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StationaryReloadController.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### StationaryReloadController.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### StationaryReloadController.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- StationaryReloadController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController.ReprInjector - **DECLARES_METHOD** -> StationaryReloadController.ReprInjector.simple (Runtime class dictionary)
- StationaryReloadController.ReprInjector - **DECLARES_METHOD** -> StationaryReloadController.ReprInjector.withParent (Runtime class dictionary)
- StationaryReloadController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- StationaryReloadController.VehicleMechanicCommand - **DECLARES_METHOD** -> StationaryReloadController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- StationaryReloadController.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- StationaryReloadController.AmmoShootPossibility - **DECLARES_METHOD** -> StationaryReloadController.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- StationaryReloadController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- StationaryReloadController.VehicleMechanicKey - **DECLARES_PROPERTY** -> StationaryReloadController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- StationaryReloadController.STATIONARY_RELOAD_STATE - **DECLARES_METHOD** -> StationaryReloadController.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- StationaryReloadController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IMechanicState - **DECLARES_METHOD** -> StationaryReloadController.IMechanicState.isTransition (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> StationaryReloadController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent - **DECLARES_METHOD** -> StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- StationaryReloadController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> StationaryReloadController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- StationaryReloadController.StationaryReloadController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController.onCollectAmmoStates (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadController.statesEvents (Runtime property descriptor)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController.tryActivate (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController._onComponentAvatarUpdate (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadController.commandsEvents (Runtime property descriptor)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController._onComponentAppearanceUpdate (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController.getAmmoState (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController._onAppearanceReady (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController.getMechanicState (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController.onDestroy (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadController.set_status (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadController.vehicleMechanicKey (Runtime property descriptor)
- StationaryReloadController.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- StationaryReloadController.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- StationaryReloadController.StationaryReloadModeState - **INHERITS** -> StationaryReloadController.StationaryReloadModeState (Runtime class __bases__)
- StationaryReloadController.StationaryReloadModeState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- StationaryReloadController.StationaryReloadModeState - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadModeState.fromComponentStatus (Runtime class dictionary)
- StationaryReloadController.StationaryReloadModeState - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadModeState.isTransition (Runtime class dictionary)
- StationaryReloadController.StationaryReloadModeState - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadModeState.sequenceTimeLeft (Runtime property descriptor)
- StationaryReloadController.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState - **DECLARES_METHOD** -> StationaryReloadController.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- StationaryReloadController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- StationaryReloadController.StationaryReloadAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadAmmoState.fromComponentStatus (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadAmmoState.stationaryBaseTime (Runtime property descriptor)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadAmmoState.stationaryTimeLeft (Runtime property descriptor)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_PROPERTY** -> StationaryReloadController.StationaryReloadAmmoState.stationaryReloadState (Runtime property descriptor)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadAmmoState.getShootPossibility (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState - **DECLARES_METHOD** -> StationaryReloadController.StationaryReloadAmmoState.isReloadingBlocked (Runtime class dictionary)
- StationaryReloadController - **IMPORTS** -> math (Runtime module namespace reference)
- StationaryReloadController - **IMPORTS** -> typing (Runtime module namespace reference)
- StationaryReloadController.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_PROPERTY** -> StationaryReloadController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_PROPERTY** -> StationaryReloadController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_PROPERTY** -> StationaryReloadController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.start (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.exit (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_PROPERTY** -> StationaryReloadController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.stop (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_PROPERTY** -> StationaryReloadController.IBattleSessionProvider.shared (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_PROPERTY** -> StationaryReloadController.IBattleSessionProvider.invitations (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider - **DECLARES_METHOD** -> StationaryReloadController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- StationaryReloadController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> StationaryReloadController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- StationaryReloadController.IMechanicStatesComponent - **DECLARES_METHOD** -> StationaryReloadController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- StationaryReloadController.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StationaryReloadController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- StationaryReloadController.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- StationaryReloadController.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)