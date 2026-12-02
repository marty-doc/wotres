# last_stand.gui.impl.battle.full_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.battle.full_stats
- **Objects:** 149
- **Updated:** 2026-12-02 11:20:37

## Objects

### last_stand.gui.impl.battle.full_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_TO_LEVEL", 
    "BATTLE_CTRL_ID", 
    "EventStats", 
    "ExtendedTextTooltip", 
    "FullEventStatsView", 
    "FullEventStatsWindow", 
    "FullStatsViewModel", 
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "LSTeamInfoStatsComponent", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "replaceNoneKwargsModel"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.EventStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_EventStats__createTeamMember", 
    "_EventStats__onArenaPeriodChange", 
    "_EventStats__sortTeammates", 
    "_EventStats__updateStats", 
    "_EventStats__updateStatsOnChangeParams", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "_onLoading", 
    "_onTeamLivesUpdated", 
    "_subscribe", 
    "_unsubscribe", 
    "_updateColumns", 
    "addVehicleInfo", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesStats", 
    "sessionProvider", 
    "updateVehiclesInfo", 
    "updateVehiclesStats", 
    "vehicleStats", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__createTeamMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__sortTeammates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userVOs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStatsOnChangeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._onTeamLivesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.EventStats._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.EventStats._updateColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.EventStats.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Security and Validation

### last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Security and Validation

### last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Security and Validation

### last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.battle.full_stats.EventStats.vehicleStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.battle.full_stats.EventStats.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.full_stats.FullEventStatsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FIRST_PHASE", 
    "_FullEventStatsView__onPhaseChanged", 
    "_FullEventStatsView__updateHeader", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe", 
    "activePhase", 
    "arenaPhases", 
    "battleGUICtrl", 
    "createToolTipContent", 
    "getLayoutID", 
    "vehicleStats", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.activePhase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.battleGUICtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.getLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.vehicleStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullEventStatsWindow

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getDifficultyLevel", 
    "getMissionTask", 
    "getMissionTitle", 
    "setDifficultyLevel", 
    "setMissionTask", 
    "setMissionTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider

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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Maps and Environment

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Maps and Environment

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getAssist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamSouls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_assist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_blocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_damage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_teamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.R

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

### last_stand.gui.impl.battle.full_stats.ViewImpl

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

### last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

### last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

### last_stand.gui.impl.battle.full_stats.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.ViewSettings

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

### last_stand.gui.impl.battle.full_stats.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.full_stats.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.full_stats.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.full_stats.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.battle.full_stats.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.full_stats.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.battle.full_stats.WindowFlags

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### last_stand.gui.impl.battle.full_stats.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.WindowLayer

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.battle.full_stats.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- last_stand.gui.impl.battle.full_stats.EventStats - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.EventStats - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._onTeamLivesUpdated (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._EventStats__onArenaPeriodChange (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.EventStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._EventStats__createTeamMember (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStatsOnChangeParams (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.EventStats.vehicleStats (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._updateColumns (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._subscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats._EventStats__sortTeammates (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.EventStats.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.activePhase (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__onPhaseChanged (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.getLayoutID (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__updateHeader (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.vehicleStats (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.arenaPhases (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.FullEventStatsView.battleGUICtrl (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTask (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTask (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTitle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTitle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.battle.full_stats.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)