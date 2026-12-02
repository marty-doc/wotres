# comp7_core.arena_components.comp7_core_equipment_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.arena_components.comp7_core_equipment_component
- **Objects:** 77
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7_core.arena_components.comp7_core_equipment_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ClientArenaComponent", 
    "Comp7CoreEquipmentComponent", 
    "FEEDBACK_EVENT_ID", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "List", 
    "Math", 
    "_AoeHealEffect", 
    "_Effect", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "math_utils", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Entities and Components

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT", 
    "_Comp7CoreEquipmentComponent__clear", 
    "_Comp7CoreEquipmentComponent__onVehicleFeedbackReceived", 
    "_Comp7CoreEquipmentComponent__sessionProvider", 
    "_Comp7CoreEquipmentComponent__updateAoeEffect", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value, effectClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Controls and Input

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.List"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPath", 
    "_updateRadius"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._Effect"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, File System and Packages

### comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._updateRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_Effect__sessionProvider", 
    "_dynObjectsCache", 
    "_getDynObjectsCacheConfig", 
    "_getParent", 
    "_getPath", 
    "_getPosition", 
    "_load", 
    "_modeController", 
    "_onLoaded", 
    "_updateRadius", 
    "destroy", 
    "isVisible", 
    "radius", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getDynObjectsCacheConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, File System and Packages

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Visual Effects

### comp7_core.arena_components.comp7_core_equipment_component._Effect._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect._updateRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Visual Effects, Entities and Components

### comp7_core.arena_components.comp7_core_equipment_component._Effect.isVisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect.radius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._Effect.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### comp7_core.arena_components.comp7_core_equipment_component.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.defaultdict"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_core.arena_components.comp7_core_equipment_component.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

## Relationships

- comp7_core.arena_components.comp7_core_equipment_component.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.defaultdict - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.defaultdict.copy (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.List - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.List._gorg (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> Math (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component._Effect (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._getPath (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._updateRadius (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> math_utils (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._getPosition (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._getParent (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component._Effect.radius (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._getDynObjectsCacheConfig (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._updateRadius (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._load (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._modeController (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._getPath (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect.start (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect.isVisible (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect.destroy (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component._Effect._onLoaded (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.destroy (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.update (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.activate (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.deactivate (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect (Runtime class dictionary)