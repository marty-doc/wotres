# grinch.gui.battle_control.controllers.equipment_key_binder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch.gui.battle_control.controllers.equipment_key_binder
- **Objects:** 58
- **Updated:** 2026-12-02 11:00:22

## Objects

### grinch.gui.battle_control.controllers.equipment_key_binder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GrinchEquipmentKeyBinder", 
    "IAmmoListener", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_addListeners", 
    "_createKeyBinding", 
    "_getNewCommand", 
    "_onEquipmentAdded", 
    "_onMappingChanged", 
    "_rebindKeys", 
    "_removeListeners", 
    "_sessionProvider", 
    "getAlias", 
    "handleAmmoKey", 
    "handleEquipmentKey", 
    "isActive", 
    "keysOffset"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._createKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._getNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._rebindKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Controls and Input

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.keysOffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "handleAmmoKey", 
    "isActive", 
    "setCurrentShellCD", 
    "setNextShellCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setCurrentShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, Events and Handlers

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setNextShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, Events and Handlers

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Social Features and Communication

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Controls and Input

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Security and Validation

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### grinch.gui.battle_control.controllers.equipment_key_binder._logger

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

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Logging and Diagnostics

## Relationships

- grinch.gui.battle_control.controllers.equipment_key_binder.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_key_binder.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.battle_control.controllers.equipment_key_binder - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setNextShellCD (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setCurrentShellCD (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.handleAmmoKey (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.isActive (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._removeListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._rebindKeys (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.keysOffset (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.getAlias (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._addListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleEquipmentKey (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._createKeyBinding (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onMappingChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleAmmoKey (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._getNewCommand (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.isActive (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder - **IMPORTS** -> CommandMapping (Runtime module namespace reference)