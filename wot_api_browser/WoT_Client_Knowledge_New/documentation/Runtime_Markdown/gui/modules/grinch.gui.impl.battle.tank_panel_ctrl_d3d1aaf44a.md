# grinch.gui.impl.battle.tank_panel_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.tank_panel_ctrl
- **Objects:** 78
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.tank_panel_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "EQUIPMENT_STAGES", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "EventsHandler", 
    "GrinchAbilities", 
    "IBattleSessionProvider", 
    "RageAbilityEvent", 
    "TankPanelCtrl", 
    "VEHICLE_VIEW_STATE", 
    "VehicleRespawnComponent", 
    "_LEFT_TRACK_DEVICE_NAME", 
    "_RIGHT_TRACK_DEVICE_NAME", 
    "_WATCHED_STATES", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES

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

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EventPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.tank_panel_ctrl.GrinchAbilities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider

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

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Visual Effects, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Ballistics and Shells, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.RageAbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_TankPanelCtrl__onEquipmentUpdated", 
    "_TankPanelCtrl__onRageVehicleStatusUpdate", 
    "_TankPanelCtrl__onVehicleStateUpdated", 
    "_TankPanelCtrl__updateMaxHealth", 
    "_TankPanelCtrl__vehicleRespawnHandler", 
    "_getListeners", 
    "_sessionProvider", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateSpeed", 
    "dispose", 
    "updateVehicleParams", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__updateMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealthFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VEHICLE_VIEW_STATE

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

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._onVehicleAppeared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.chooseSpawnGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onSetSpawnTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onVehicleRespawned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_respawnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_spawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.waitForRespawnReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.tank_panel_ctrl._LEFT_TRACK_DEVICE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

leftTrack0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles, Vehicle Physics and Movement

### grinch.gui.impl.battle.tank_panel_ctrl._RIGHT_TRACK_DEVICE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rightTrack0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles, Vehicle Physics and Movement

## Relationships

- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealthFromServer (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.updateVehicleParams (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealth (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__updateMaxHealth (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateSpeed (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateDeviceState (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onSetSpawnTime (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onVehicleRespawned (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.RageAbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES - **DECLARES_METHOD** -> grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.tank_panel_ctrl.EventPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.impl.battle.tank_panel_ctrl.GrinchAbilities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)