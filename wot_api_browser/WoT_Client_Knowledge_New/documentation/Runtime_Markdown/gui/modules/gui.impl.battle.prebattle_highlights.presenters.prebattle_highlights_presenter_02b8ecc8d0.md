# gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter
- **Objects:** 67
- **Updated:** 2026-12-02 11:06:07

## Objects

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "PrebattleHighlightsPresenter", 
    "StatisticsSubPresenter", 
    "SubModelPresenter", 
    "VehicleMarkersSubPresenter", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider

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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter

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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPresenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_StatisticsSubPresenter__sessionProvider", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleMarkersSubPresenter__initMarkers", 
    "_VehicleMarkersSubPresenter__sessionProvider", 
    "_VehicleMarkersSubPresenter__setPlayerInfo", 
    "_VehicleMarkersSubPresenter__setPrestigeInfo", 
    "_VehicleMarkersSubPresenter__setVehicleInfo", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Vehicles, Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter._logger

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
      "type": "BWLogging.BWLogger"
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

- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._getEvents (Runtime class dictionary)