# gui.Scaleform.managers.battle_input

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.managers.battle_input
- **Objects:** 54
- **Updated:** 2026-12-02 11:03:47

## Objects

### gui.Scaleform.managers.battle_input

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/battle_input.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleGUIKeyHandler", 
    "BattleGameInputMgr", 
    "CTRL_MODE_NAME", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "Keys", 
    "SoftException", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "dependency", 
    "event_dispatcher", 
    "isPlayerAvatar"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGUIKeyHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGUIKeyHandler.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleGameInputMgr__consumers", 
    "_BattleGameInputMgr__ctrlModeName", 
    "_BattleGameInputMgr__keyHandlers", 
    "commendationsCtrl", 
    "enterGuiControlMode", 
    "guiSessionProvider", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "start", 
    "stop", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.enterGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.hasGuiControlModeConsumers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *consumersIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.leaveGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.registerGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.unregisterGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.managers.battle_input.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Security and Validation

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Replays and Battle Recording

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Vehicles

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Vehicles

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Vehicles

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Vehicles

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Vehicles

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.ICommendationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.ICommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.ICommendationsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.ICommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.ICommendationsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.Scaleform.managers.battle_input.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Logging and Diagnostics

### gui.Scaleform.managers.battle_input.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

## Relationships

- gui.Scaleform.managers.battle_input.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.ICommendationsController - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.ICommendationsController - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.Scaleform.managers.battle_input - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.managers.battle_input - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.managers.battle_input - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input.BattleGUIKeyHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.BattleGUIKeyHandler - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.stop (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.start (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.handleKey (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.battle_input.BattleGameInputMgr.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.managers.battle_input - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)