# last_stand.gui.battle_control.controllers.equipment_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.equipment_items
- **Objects:** 90
- **Updated:** 2026-12-02 11:20:27

## Objects

### last_stand.gui.battle_control.controllers.equipment_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BOOSTER_FACTOR_NAMES", 
    "BigWorld", 
    "DEVICE_STATE_DESTROYED", 
    "DynComponentsGroup", 
    "DynComponentsGroupItem", 
    "DynComponentsGroupReplayItem", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "LSDamageShield", 
    "LSEquipmentItem", 
    "LSEquipmentItemBase", 
    "LSEquipmentReplayItem", 
    "LSSituationalEquipmentItem", 
    "SERVER_TICK_LENGTH", 
    "VehicleMechanicKeys", 
    "_AbilityWithDuration", 
    "_ActivationError", 
    "_FastReload", 
    "_HpRepairAndCrewHeal", 
    "_LSInstantShot", 
    "_NitroEquipmentItem", 
    "_NitroEquipmentItemBase", 
    "_NitroEquipmentReplayItem", 
    "absolute_import", 
    "avatar_getter", 
    "ceil", 
    "decimal_round", 
    "dependency", 
    "division", 
    "getVehicleBoosterFactorsComponent", 
    "time", 
    "vehicle_getter", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.BOOSTER_FACTOR_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ABILITY_COST", 
    "ABILITY_DURATION", 
    "ABILITY_RADIUS", 
    "ALL", 
    "HEAL", 
    "OBELISK_TRANSLATED_DAMAGE", 
    "PICK_UP_RADIUS", 
    "PICK_UP_SOULS", 
    "RECEIVE_SOULS_AFTER_WAVE", 
    "RESTORE_SOULS_ON_RESPAWN", 
    "RETENTION_FACTORS", 
    "SOULS_CAPACITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.DEVICE_STATE_DESTROYED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

destroyed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic

### last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic

### last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider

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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Controls and Input

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BLOCKED_COMPONENT", 
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDurationSeconds", 
    "_getUsageCost", 
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getDurationSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getUsageCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "inCriticalCondition"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase.inCriticalCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDurationSeconds", 
    "_getUsageCost", 
    "canActivate", 
    "getCooldownPercents", 
    "update"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase", 
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getDurationSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getUsageCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.getCooldownPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.VehicleMechanicKeys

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ActivationError(key, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivationError object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivationError object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._FastReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DEVICES", 
    "ERROR_NAME", 
    "INSTANT_RELOAD", 
    "_canActivateFast", 
    "_canActivateInstant", 
    "canActivate", 
    "getEntitiesIterator", 
    "guiSessionProvider"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateFast

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateInstant

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._FastReload.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._FastReload.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_COOLDOWN", 
    "activate", 
    "isInCooldown"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase", 
    "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "inCriticalCondition"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase", 
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase.inCriticalCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase", 
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_items.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.getVehicleBoosterFactorsComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_items.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

## Relationships

- last_stand.gui.battle_control.controllers.equipment_items - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase.inCriticalCondition (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getDurationSeconds (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getUsageCost (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase.inCriticalCondition (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._ActivationError._make (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items._ActivationError.ctx (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._ActivationError._replace (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._ActivationError._asdict (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.equipment_items._ActivationError.key (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.activate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.isInCooldown (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.BOOSTER_FACTOR_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._FastReload.getEntitiesIterator (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateFast (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateInstant (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items._FastReload.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items - **IMPORTS** -> time (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroup - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **INHERITS** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getDurationSeconds (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getUsageCost (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.getCooldownPercents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.update (Runtime class dictionary)