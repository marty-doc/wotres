# vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models
- **Objects:** 77
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "CANT_SHOOT_ERROR", 
    "DefaultComponentAmmoState", 
    "IBattleSessionProvider", 
    "IOverheatGunComponentParams", 
    "IOverheatGunMechanicState", 
    "OVERHEAT_GUN_STATE", 
    "OverheatGunAmmoState", 
    "OverheatGunComponentParams", 
    "OverheatGunMechanicState", 
    "ReprInjector", 
    "absolute_import", 
    "dependency", 
    "division", 
    "math", 
    "messageArgs", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.BATTLE_CHAT_COMMAND_NAMES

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.CANT_SHOOT_ERROR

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatWarnPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overheatState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.isOverheated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, temperatureGunState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OVERHEAT_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OverheatGunAmmoState__sessionProvider", 
    "canShootValidation", 
    "getSpecialReloadMessage"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatWarnPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "isTransition", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overheatState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isOverheated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, temperatureGunState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OVERHEAT_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models - **IMPORTS** -> math (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.getSpecialReloadMessage (Runtime class dictionary)