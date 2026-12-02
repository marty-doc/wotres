# gui.Scaleform.managers.ColorSchemeManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.managers.ColorSchemeManager
- **Objects:** 97
- **Updated:** 2026-12-02 11:03:46

## Objects

### gui.Scaleform.managers.ColorSchemeManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/ColorSchemeManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleColorSchemeManager", 
    "BigWorld", 
    "ColorSchemeManager", 
    "ColorSchemeManagerMeta", 
    "GuiColorsLoader", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "absolute_import", 
    "dependency", 
    "division"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleColorSchemeManager__onTeamChanged", 
    "_BattleColorSchemeManager__set3DFlagsColors", 
    "_BattleColorSchemeManager__set3DFlagsEmblem", 
    "_dispose", 
    "_populate", 
    "invalidateArenaInfo", 
    "sessionProvider", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ColorSchemeManager__onAccountSettingsChange", 
    "_dispose", 
    "_makeAdjustTuple", 
    "_makeRGB", 
    "_packRGB", 
    "_populate", 
    "getColorGroup", 
    "getColorScheme", 
    "getIsColorBlind", 
    "getRGBA", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeAdjustTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._packRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rgba)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getIsColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getRGBA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_updateS", 
    "getColorScheme", 
    "getIsColorBlind"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getIsColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider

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

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **INHERITS** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getColorScheme (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager - **IMPORTS** -> gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorGroup (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorScheme (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeRGB (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._packRGB (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getRGBA (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeAdjustTuple (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)