# gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter
- **Objects:** 67
- **Updated:** 2026-12-02 11:06:08

## Objects

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/prebattle_highlights/presenters/statistics_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "PrebattleHighlightsPlayerStatsModel", 
    "StatisticsSubPresenter", 
    "StatsParameterModel", 
    "SubModelPresenter", 
    "_STATS_PARAMS_TO_MODEL_MAP", 
    "absolute_import", 
    "dependency", 
    "getStatsParametersToModelMap", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getStatsParams", 
    "getStatsParamsType", 
    "getVehId", 
    "setStatsParams", 
    "setVehId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParamsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getVehId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setStatsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setVehId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ACCOUNT_BATTLES_COUNT", 
    "ACCOUNT_FUN_AGE", 
    "ACCOUNT_FUN_TREES_DESTROYED", 
    "ACCOUNT_SESSION_BATTLES_COUNT", 
    "ACCOUNT_SESSION_TOTAL_ASSISTED", 
    "ACCOUNT_SESSION_TOTAL_DAMAGE_BLOCKED_BY_ARMOR", 
    "ACCOUNT_SESSION_TOTAL_DAMAGE_DEALT", 
    "ACCOUNT_SESSION_TOTAL_FRAGS", 
    "ACCOUNT_SESSION_TOTAL_SPOTTED", 
    "ACCOUNT_SESSION_TOTAL_TANKS_USED", 
    "ACCOUNT_SESSION_TOTAL_WINS", 
    "ACCOUNT_SESSION_WIN_STREAK", 
    "ACCOUNT_TOTAL_DAMAGE_DEALT", 
    "ACCOUNT_TOTAL_MILEAGE", 
    "ACCOUNT_TOTAL_SPOTTED", 
    "ACCOUNT_TOTAL_WINS", 
    "CURRENT_TANK_ASSISTED", 
    "CURRENT_TANK_BATTLES_COUNT", 
    "CURRENT_TANK_DAMAGE_BLOCKED_BY_ARMOR", 
    "CURRENT_TANK_DAMAGE_DEALT", 
    "CURRENT_TANK_FRAGS", 
    "CURRENT_TANK_SESSION_BATTLES_COUNT", 
    "CURRENT_TANK_SESSION_MAX_ASSISTED", 
    "CURRENT_TANK_SESSION_MAX_DAMAGE_BLOCKED_BY_ARMOR", 
    "CURRENT_TANK_SESSION_MAX_DAMAGE_DEALT", 
    "CURRENT_TANK_SESSION_MAX_FRAGS", 
    "CURRENT_TANK_SESSION_MAX_SPOTTED", 
    "CURRENT_TANK_SESSION_MAX_SURVIVED", 
    "CURRENT_TANK_SESSION_WIN_STREAK", 
    "CURRENT_TANK_SPOTTED", 
    "CURRENT_TANK_WINS", 
    "_initialize", 
    "getParameter", 
    "getValue", 
    "setParameter", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.getStatsParametersToModelMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setParameter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getParameter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setValue (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getValue (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParamsType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParams (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setStatsParams (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)