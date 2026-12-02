# AffectComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AffectComponent
- **Objects:** 68
- **Updated:** 2026-12-02 10:56:35

## Objects

### AffectComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AffectComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AffectComponent", 
    "AffectComponentsSystem", 
    "BREvents", 
    "BigWorld", 
    "CGF", 
    "FireCircleAffectComponent", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "RepairAffectComponent", 
    "TrapAffectComponent", 
    "_DAMAGE_OVER_TIME_ZONE_", 
    "_FIRE_CIRCLE_ZONE_", 
    "_HEAL_OVER_TIME_ZONE_", 
    "_ZONE_ACTIVATE_EVENT_", 
    "_ZONE_DEACTIVATE_EVENT_", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getEffectConfig", 
    "getInfluenceZoneType", 
    "logging", 
    "nextTick"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent.AffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AffectComponent__guiSessionProvider", 
    "_activateSoundEvent", 
    "_createParticles", 
    "_deactivateSoundEvent", 
    "_onUpdateObservedVehicleData", 
    "_onVehicleKilled", 
    "_removeParticles", 
    "activate", 
    "deactivate", 
    "getVehicleConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent.AffectComponent._activateSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### AffectComponent.AffectComponent._createParticles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### AffectComponent.AffectComponent._deactivateSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### AffectComponent.AffectComponent._onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AffectComponent.AffectComponent._onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AffectComponent.AffectComponent._removeParticles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### AffectComponent.AffectComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent.AffectComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent.AffectComponent.getVehicleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### AffectComponent.AffectComponentsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FireCircleActivated", 
    "FireCircleDeactivated", 
    "Reactions", 
    "RepairActivated", 
    "RepairDeactivated", 
    "TrapActivated", 
    "TrapDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### AffectComponent.AffectComponentsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.AffectComponentsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### AffectComponent.BREvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### AffectComponent.BREvents.getSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.BREvents"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### AffectComponent.BREvents.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.BREvents"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### AffectComponent.BREvents.playSoundPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.BREvents"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### AffectComponent.FireCircleAffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent.IBattleDynamicObjectsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### AffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### AffectComponent.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider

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

### AffectComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AffectComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### AffectComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### AffectComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### AffectComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### AffectComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AffectComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AffectComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AffectComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AffectComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AffectComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AffectComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AffectComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AffectComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### AffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### AffectComponent.RepairAffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_RepairAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent.TrapAffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TrapAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AffectComponent._DAMAGE_OVER_TIME_ZONE_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### AffectComponent._FIRE_CIRCLE_ZONE_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### AffectComponent._HEAL_OVER_TIME_ZONE_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### AffectComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### AffectComponent.getEffectConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (influenceZoneType, config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Resources and Configuration

### AffectComponent.getInfluenceZoneType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pointDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### AffectComponent.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

## Relationships

- AffectComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AffectComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AffectComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AffectComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.start (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AffectComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AffectComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AffectComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AffectComponent.AffectComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent.activate (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent._activateSoundEvent (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent.deactivate (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent._removeParticles (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent._onVehicleKilled (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent.getVehicleConfig (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent._deactivateSoundEvent (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- AffectComponent.AffectComponent - **DECLARES_METHOD** -> AffectComponent.AffectComponent._createParticles (Runtime class dictionary)
- AffectComponent.TrapAffectComponent - **INHERITS** -> AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent.BREvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AffectComponent.BREvents - **DECLARES_METHOD** -> AffectComponent.BREvents.playSound (Runtime class dictionary)
- AffectComponent.BREvents - **DECLARES_METHOD** -> AffectComponent.BREvents.getSoundObject (Runtime class dictionary)
- AffectComponent.BREvents - **DECLARES_METHOD** -> AffectComponent.BREvents.playSoundPos (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AffectComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AffectComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AffectComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AffectComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AffectComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- AffectComponent.AffectComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- AffectComponent.AffectComponentsSystem - **DECLARES_METHOD** -> AffectComponent.AffectComponentsSystem.update (Runtime class dictionary)
- AffectComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AffectComponent.FireCircleAffectComponent - **INHERITS** -> AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- AffectComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AffectComponent.RepairAffectComponent - **INHERITS** -> AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- AffectComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)