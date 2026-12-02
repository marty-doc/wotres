# gui.impl.battle.prebattle_highlights.prebattle_highlights_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.prebattle_highlights.prebattle_highlights_view
- **Objects:** 140
- **Updated:** 2026-12-02 11:06:07

## Objects

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BattleGUIKeyHandler", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "PrebattleHighlightsPresenter", 
    "PrebattleHighlightsView", 
    "PrebattleHighlightsViewModel", 
    "PrebattleHighlightsWindow", 
    "PrebattleHintsViewModel", 
    "R", 
    "VIEW_ALIAS", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.APP_NAME_SPACE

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.GameEvent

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Entities and Components

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PrebattleHighlightsPresenter__onStartPbhStage", 
    "_PrebattleHighlightsPresenter__sessionProvider", 
    "_getEvents", 
    "addSubPresenter", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPresenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_LAYOUT_ID", 
    "_PrebattleHighlightsView__appLoader", 
    "_PrebattleHighlightsView__isIngameMenuShown", 
    "_PrebattleHighlightsView__onPrebattleHighlightsStart", 
    "_PrebattleHighlightsView__onVehiclesDataReady", 
    "_PrebattleHighlightsView__sessionProvider", 
    "_VIEW_MODEL_CLASS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "_onDisconnected", 
    "handleEscKey", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__isIngameMenuShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onPrebattleHighlightsStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onVehiclesDataReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._VIEW_MODEL_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._battleApp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DESERT_MAP_TYPE", 
    "PBH_INTRO", 
    "PBH_OUTRO", 
    "PBH_STAGE", 
    "SUMMER_MAP_TYPE", 
    "WINTER_MAP_TYPE", 
    "_initialize", 
    "getCurrentState", 
    "getHistoricalCompliance", 
    "getMapType", 
    "getMarkers", 
    "getMarkersType", 
    "getPlayersStats", 
    "getPlayersStatsType", 
    "setCurrentState", 
    "setHistoricalCompliance", 
    "setMapType", 
    "setMarkers", 
    "setPlayersStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getHistoricalCompliance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMapType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setHistoricalCompliance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMapType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setPlayersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_onReady"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCanSkip", 
    "getHintType", 
    "getIsColorBlind", 
    "setCanSkip", 
    "setHintType", 
    "setIsColorBlind"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getCanSkip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getHintType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getIsColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setCanSkip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setHintType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setIsColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.R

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowFlags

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowLayer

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

## Relationships

- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStatsType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMapType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setPlayersStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setCurrentState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getCurrentState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMapType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setHistoricalCompliance (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkersType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getHistoricalCompliance (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow._onReady (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **INHERITS** -> gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.viewModel (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onPrebattleHighlightsStart (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._onDisconnected (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._VIEW_MODEL_CLASS (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__isIngameMenuShown (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.handleEscKey (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._battleApp (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onVehiclesDataReady (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setHintType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getHintType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getIsColorBlind (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setCanSkip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setIsColorBlind (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getCanSkip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)