# last_stand.gui.impl.battle.help_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.battle.help_view
- **Objects:** 138
- **Updated:** 2026-12-02 11:20:38

## Objects

### last_stand.gui.impl.battle.help_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/battle/help_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "HelpView", 
    "HelpWindow", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "R", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.APP_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.HelpView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "_sessionProvider", 
    "getLayoutId"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.HelpView._battleApp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.HelpView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.HelpView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.HelpView.getLayoutId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.HelpWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.battle.help_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Entities and Components

### last_stand.gui.impl.battle.help_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider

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

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.help_view.R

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

### last_stand.gui.impl.battle.help_view.ViewImpl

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

### last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.help_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### last_stand.gui.impl.battle.help_view.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.help_view.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.help_view.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.help_view.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.help_view.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.battle.help_view.ViewSettings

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

### last_stand.gui.impl.battle.help_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.help_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.help_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.help_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.help_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.help_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.help_view.WindowFlags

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

### last_stand.gui.impl.battle.help_view.WindowImpl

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

### last_stand.gui.impl.battle.help_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowLayer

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

### last_stand.gui.impl.battle.help_view._logger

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

## Relationships

- last_stand.gui.impl.battle.help_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.battle.help_view.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setReal (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getBool (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getMap (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getValue (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addResourceProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getViewModel (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addStringProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setArray (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setResource (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getArray (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getNumber (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addMapProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setNumber (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setView (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel.rollback (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addArrayProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getView (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addRealProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addNumberProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setMap (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setString (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getResource (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getString (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel.hold (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setBool (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel.transaction (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setViewModel (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._setValue (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._getReal (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addBoolProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel._addViewProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewModel.commit (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.HelpView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.HelpView - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.HelpView._battleApp (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.HelpView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.HelpView._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.HelpView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.HelpView.getLayoutId (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.HelpView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.HelpView._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.battle.help_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.HelpWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.help_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.impl.battle.help_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.battle.help_view.IAppLoader.destroyBattle (Runtime class dictionary)