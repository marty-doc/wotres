# last_stand.gui.impl.battle.battle_loading_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.battle.battle_loading_view
- **Objects:** 91
- **Updated:** 2026-12-02 11:20:37

## Objects

### last_stand.gui.impl.battle.battle_loading_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/battle/battle_loading_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BattleLoadingView", 
    "BattleLoadingWindow", 
    "EventLoadingViewModel", 
    "IArenaLoadController", 
    "IBattleSessionProvider", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "replaceNoneKwargsModel"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleLoadingView__updateProgress", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "sessionProvider", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._BattleLoadingView__updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "sessionProvider"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "setCurrentProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider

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

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.battle_loading_view.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.battle_loading_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### last_stand.gui.impl.battle.battle_loading_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView.updateSpaceLoadProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._BattleLoadingView__updateProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.battle.battle_loading_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.battle.battle_loading_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.setCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.getCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)