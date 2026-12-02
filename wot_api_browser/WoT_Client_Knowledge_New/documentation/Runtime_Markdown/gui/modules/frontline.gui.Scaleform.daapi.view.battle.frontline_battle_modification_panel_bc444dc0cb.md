# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel
- **Objects:** 73
- **Updated:** 2026-12-02 10:59:01

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_modification_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "EVENT_BUS_SCOPE", 
    "FLBattleTypeDescription", 
    "FrontlineBattleModificationPanel", 
    "FrontlineModificationPanelMeta", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_playerEvents"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.EVENT_BUS_SCOPE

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FLBattleTypeDescription__getDescription", 
    "_FLBattleTypeDescription__getRI", 
    "_FLBattleTypeDescription__getRS", 
    "getBattleTypeIconPath", 
    "getDescription", 
    "getShortDescription", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription._FLBattleTypeDescription__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (descriptionType, reservesModifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription._FLBattleTypeDescription__getRI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription._FLBattleTypeDescription__getRS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=, sizeFolder=c_136x136)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontlineBattleModificationPanel__animationHide", 
    "_FrontlineBattleModificationPanel__animationStart", 
    "_FrontlineBattleModificationPanel__getData", 
    "_FrontlineBattleModificationPanel__sessionProvider", 
    "_dispose", 
    "_isVisible", 
    "_lastPeriod", 
    "_onBattleLoading", 
    "_onRoundStarted", 
    "_populate"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineModificationPanelMeta.FrontlineModificationPanelMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._FrontlineBattleModificationPanel__animationHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._FrontlineBattleModificationPanel__animationStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._FrontlineBattleModificationPanel__getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._onRoundStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_setVisibleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta.as_setVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getShortDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription._FLBattleTypeDescription__getRI (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription._FLBattleTypeDescription__getDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription.getBattleTypeIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FLBattleTypeDescription._FLBattleTypeDescription__getRS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta.as_setVisibleS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineModificationPanelMeta.as_setDataS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineModificationPanelMeta.FrontlineModificationPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._onRoundStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._FrontlineBattleModificationPanel__animationHide (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._onBattleLoading (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._FrontlineBattleModificationPanel__getData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.FrontlineBattleModificationPanel._FrontlineBattleModificationPanel__animationStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_modification_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)