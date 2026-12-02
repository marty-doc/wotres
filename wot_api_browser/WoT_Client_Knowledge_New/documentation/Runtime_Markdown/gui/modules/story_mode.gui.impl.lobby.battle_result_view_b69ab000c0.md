# story_mode.gui.impl.lobby.battle_result_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.battle_result_view
- **Objects:** 330
- **Updated:** 2026-12-02 11:22:57

## Objects

### story_mode.gui.impl.lobby.battle_result_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/battle_result_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BattleResultStatTooltip", 
    "BattleResultView", 
    "BattleResultViewModel", 
    "BattleResultsWindow", 
    "BigWorld", 
    "DEATH_REASON_ALIVE", 
    "DISPLAY_ALL_AWARDS", 
    "DestroyWindowOnDisconnectMixin", 
    "IBattlePassController", 
    "IBattleResultsService", 
    "ILobbyContext", 
    "IStoryModeController", 
    "IStoryModeFadingController", 
    "LOGGER_NAME", 
    "LogButtons", 
    "MissionType", 
    "PLAYER_TEAM_RESULT", 
    "POST_BATTLE_MUSIC_LOSE", 
    "POST_BATTLE_MUSIC_WIN", 
    "PostBattleWindowLogger", 
    "ProgressLevelModel", 
    "R", 
    "SequenceIDGenerator", 
    "SoundGroups", 
    "StatEnum", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "formatAndFillRewards", 
    "g_clanCache", 
    "getLogger", 
    "getTasksCount", 
    "showCongratulationsWindow", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BackportTooltipWindow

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

### story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleResultStatTooltip__detailedStats", 
    "_BattleResultStatTooltip__fillViewModel", 
    "_BattleResultStatTooltip__infoList", 
    "_BattleResultStatTooltip__stat", 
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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip._BattleResultStatTooltip__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_BattleResultView__arenaUniqueId", 
    "_BattleResultView__bonusCache", 
    "_BattleResultView__createProgressModel", 
    "_BattleResultView__fillProgressLevels", 
    "_BattleResultView__fillRewards", 
    "_BattleResultView__fillViewModel", 
    "_BattleResultView__getDetailedStatsForStatTooltip", 
    "_BattleResultView__getInfoListFotStatTooltip", 
    "_BattleResultView__idGen", 
    "_BattleResultView__onClose", 
    "_ICON_ASSIST", 
    "_ICON_DAMAGE", 
    "_ICON_DAMAGE_BLOCKED", 
    "_ICON_KILLS", 
    "_ICON_OBJECTIVES", 
    "_MAIN_REWARDS", 
    "_MAX_BONUSES_IN_VIEW", 
    "_MAX_OBJECTIVES_COUNT", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battlePass", 
    "_battleResultsService", 
    "_fadeManager", 
    "_finalize", 
    "_getEvents", 
    "_lobbyContext", 
    "_onLoaded", 
    "_onLoading", 
    "_storyModeCtrl", 
    "_uiLogger", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__createProgressModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, icon, name, stat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillProgressLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionProgressModel, progressLevelsModels, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainRewardsModel, otherRewardsModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getDetailedStatsForStatTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getInfoListFotStatTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_initialize", 
    "getHasAutoCompleteTasks", 
    "getInfoDescription", 
    "getInfoName", 
    "getIsOnboarding", 
    "getIsVictory", 
    "getMainRewards", 
    "getMainRewardsType", 
    "getMissionId", 
    "getMissionProgressType", 
    "getOtherRewards", 
    "getOtherRewardsType", 
    "getPlayerStatus", 
    "getProgressLevels", 
    "getProgressLevelsType", 
    "getSubTitle", 
    "getTitle", 
    "getVehicleName", 
    "missionProgress", 
    "onContinue", 
    "onQuit", 
    "setHasAutoCompleteTasks", 
    "setInfoDescription", 
    "setInfoName", 
    "setIsOnboarding", 
    "setIsVictory", 
    "setMainRewards", 
    "setMissionId", 
    "setOtherRewards", 
    "setPlayerStatus", 
    "setProgressLevels", 
    "setSubTitle", 
    "setTitle", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getHasAutoCompleteTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getInfoDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getInfoName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getIsOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getIsVictory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMainRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMissionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMissionProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getOtherRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getOtherRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getPlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getProgressLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getProgressLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.missionProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setHasAutoCompleteTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setInfoDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setInfoName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setIsOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setIsVictory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setMissionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setOtherRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setPlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setProgressLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.lobby.battle_result_view.BattleResultsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin", 
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### story_mode.gui.impl.lobby.battle_result_view.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.DISPLAY_ALL_AWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DestroyWindowOnDisconnectMixin__disconnectHandler", 
    "_finalize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin._DestroyWindowOnDisconnectMixin__disconnectHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin"
}

### story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin"
}

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.lobby.battle_result_view.LogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.LogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.LogButtons"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.MissionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.battle_result_view.MissionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.MissionType"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.battle_result_view.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.POST_BATTLE_MUSIC_LOSE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reward_tank_marathon_A122_TS_5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.POST_BATTLE_MUSIC_WIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui_reward_v1_special

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.PostBattleWindowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.MissionWindowLogger"
  ]
}

### story_mode.gui.impl.lobby.battle_result_view.PostBattleWindowLogger.logOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.PostBattleWindowLogger"
}

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getName", 
    "getStat", 
    "getValue", 
    "setIcon", 
    "setName", 
    "setStat", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getStat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setStat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.StatEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_USE", 
    "ASSIST", 
    "DAMAGE", 
    "KILLS", 
    "MISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.StatEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.StatEnum"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.battle_result_view.WindowFlags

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

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl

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

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.battle_result_view.WindowImpl"
}

### story_mode.gui.impl.lobby.battle_result_view.WindowLayer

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

### story_mode.gui.impl.lobby.battle_result_view._logger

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.lobby.battle_result_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.formatAndFillRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, rewardsModel, idGenerator, bonusCache, maxBonusesInView)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### story_mode.gui.impl.lobby.battle_result_view.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.lobby.battle_result_view.getTasksCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progressInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.battle_result_view.showCongratulationsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.impl.lobby.battle_result_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

## Relationships

- story_mode.gui.impl.lobby.battle_result_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isDisabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasExtra (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.activateChapter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterState (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isPaused (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getState (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isHoliday (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isActive (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isBought (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.isVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setStat (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getIcon (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.setIcon (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ProgressLevelModel.getStat (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.requestResults (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.postResult (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.MissionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.MissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.MissionType - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.MissionType._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultStatTooltip._BattleResultStatTooltip__fillViewModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__onClose (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillProgressLevels (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getInfoListFotStatTooltip (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._getEvents (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__createProgressModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillViewModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getDetailedStatsForStatTooltip (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultView._onLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.max (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.next (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.LogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.LogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.LogButtons - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.LogButtons._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getOtherRewardsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setTitle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMainRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setHasAutoCompleteTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setInfoDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setPlayerStatus (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setVehicleName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getSubTitle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setInfoName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getHasAutoCompleteTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMainRewardsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setProgressLevels (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getIsVictory (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setIsVictory (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getVehicleName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setSubTitle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getMissionProgressType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getPlayerStatus (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getProgressLevels (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getTitle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getIsOnboarding (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getProgressLevelsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getInfoDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.missionProgress (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getInfoName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.getOtherRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setMainRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setOtherRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel.setIsOnboarding (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.BattleResultViewModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeFadingController.show (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultsWindow - **INHERITS** -> story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.BattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.PostBattleWindowLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.PostBattleWindowLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.PostBattleWindowLogger.logOpen (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.battle_result_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- story_mode.gui.impl.lobby.battle_result_view.StatEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.StatEnum - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.StatEnum._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onClosed (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onMinimize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl.center (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl.area (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl.move (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl.cascade (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl.windowModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin._DestroyWindowOnDisconnectMixin__disconnectHandler (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.DestroyWindowOnDisconnectMixin._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)