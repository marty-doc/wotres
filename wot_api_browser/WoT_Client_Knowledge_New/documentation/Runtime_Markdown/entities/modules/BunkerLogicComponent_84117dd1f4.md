# BunkerLogicComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/BunkerLogicComponent
- **Objects:** 59
- **Updated:** 2026-12-02 10:56:45

## Objects

### BunkerLogicComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/BunkerLogicComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "BunkerLogicComponent", 
    "BunkerLogicComponentDescriptor", 
    "CGF", 
    "DynamicScriptComponent", 
    "ENTITY_IN_FOCUS_TYPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "absolute_import", 
    "dependency", 
    "registerReplicableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_activateGameObject", 
    "_onBunkerDestroyed", 
    "_onVehicleFeedbackReceived", 
    "bunkerDestroyed", 
    "destroyedChild", 
    "destructibleEntityId", 
    "highlightBunker", 
    "markerDistance", 
    "resistAttackReasons", 
    "sessionProvider", 
    "startLogic", 
    "stopLogic", 
    "transitionChild"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent._activateGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObjectID, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent._onBunkerDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, entityInFocusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BunkerLogicComponent.BunkerLogicComponent.bunkerDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent.destroyedChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent.highlightBunker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent.startLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent.stopLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponent.transitionChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.BunkerLogicComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "destroyedChild", 
    "destructibleEntityId", 
    "domain", 
    "editorTitle", 
    "markerDistance", 
    "resistAttackReasons", 
    "transitionChild"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### BunkerLogicComponent.BunkerLogicComponentDescriptor.destroyedChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Python API and Object Model

### BunkerLogicComponent.BunkerLogicComponentDescriptor.destructibleEntityId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponentDescriptor"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Python API and Object Model

### BunkerLogicComponent.BunkerLogicComponentDescriptor.markerDistance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Python API and Object Model

### BunkerLogicComponent.BunkerLogicComponentDescriptor.resistAttackReasons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### BunkerLogicComponent.BunkerLogicComponentDescriptor.transitionChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### BunkerLogicComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.ENTITY_IN_FOCUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### BunkerLogicComponent.FEEDBACK_EVENT_ID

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### BunkerLogicComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### BunkerLogicComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### BunkerLogicComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### BunkerLogicComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### BunkerLogicComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### BunkerLogicComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### BunkerLogicComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### BunkerLogicComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### BunkerLogicComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BunkerLogicComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BunkerLogicComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BunkerLogicComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BunkerLogicComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BunkerLogicComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### BunkerLogicComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### BunkerLogicComponent.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BunkerLogicComponent.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- BunkerLogicComponent.BunkerLogicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BunkerLogicComponent.BunkerLogicComponent - **INHERITS** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor (Runtime class __bases__)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent.highlightBunker (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent.bunkerDestroyed (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent._onBunkerDestroyed (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent._activateGameObject (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent.stopLogic (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent.transitionChild (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent._onVehicleFeedbackReceived (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent.startLogic (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponent.destroyedChild (Runtime class dictionary)
- BunkerLogicComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- BunkerLogicComponent.BunkerLogicComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponentDescriptor.markerDistance (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponentDescriptor.resistAttackReasons (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponentDescriptor.transitionChild (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponentDescriptor.destructibleEntityId (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> BunkerLogicComponent.BunkerLogicComponentDescriptor.destroyedChild (Runtime class dictionary)
- BunkerLogicComponent.DynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- BunkerLogicComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- BunkerLogicComponent.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BunkerLogicComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BunkerLogicComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BunkerLogicComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.start (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BunkerLogicComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BunkerLogicComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BunkerLogicComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BunkerLogicComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- BunkerLogicComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- BunkerLogicComponent.ENTITY_IN_FOCUS_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)