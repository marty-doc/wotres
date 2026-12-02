# last_stand.gui.impl.lobby.battle_result_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.battle_result_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:50

## Objects

### last_stand.gui.impl.lobby.battle_result_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_TO_LEVEL", 
    "AWARDS_SIZES", 
    "ArenaType", 
    "BackportTooltipWindow", 
    "BaseView", 
    "BattleResultStats", 
    "BattleResultView", 
    "BattleResultViewModel", 
    "BattleResultWindow", 
    "BattleResultsEnv", 
    "BonusItemViewModel", 
    "Currency", 
    "DifficultyState", 
    "DifficultyTooltipView", 
    "ExtendedTextTooltip", 
    "IBattleResultsService", 
    "IEventBattlesController", 
    "IItemsCache", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "ILSQuestsUICache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LSBonusesAwardsComposer", 
    "LS_VEHILCE_DAILY_QUEST", 
    "LastStandVO", 
    "PBS_ENTER", 
    "PBS_EXIT", 
    "PLAYER_TEAM_RESULT", 
    "PointsTooltipView", 
    "ProgressPointsSettings", 
    "R", 
    "SequenceIDGenerator", 
    "TeamMemberBanType", 
    "TokensBonus", 
    "VEHICLE_TAGS", 
    "ViewFlags", 
    "ViewSettings", 
    "WWISE", 
    "WindowFlags", 
    "WindowImpl", 
    "_R_BACKPORT_TOOLTIP", 
    "_R_POINTS_TOOLTIP", 
    "absolute_import", 
    "createTooltipData", 
    "dependency", 
    "getBonusPriority", 
    "getFormattedMissionsList", 
    "getImgName", 
    "getLSBattleResultAwardFormatter", 
    "getNonQuestBonuses", 
    "mergeBonuses", 
    "playSound", 
    "range", 
    "showLootBoxMainViewInQueue"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BackportTooltipWindow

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

### last_stand.gui.impl.lobby.battle_result_view.BaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BaseView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BaseView._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.BaseView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BaseView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.BaseView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.BaseView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BaseView"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_BattleResultStats__canCreateSquad", 
    "_BattleResultStats__checkFriendOnDelay", 
    "_BattleResultStats__checkUserStatusUpdate", 
    "_BattleResultStats__fillViewModel", 
    "_BattleResultStats__isFriend", 
    "_BattleResultStats__isPlayerInIgnoreList", 
    "_BattleResultStats__isPlayerInSquad", 
    "_BattleResultStats__isRequestFriendSent", 
    "_BattleResultStats__isRequestSquadSent", 
    "_BattleResultStats__makeTeamMemberModel", 
    "_BattleResultStats__onStatusChangedContextMenu", 
    "_BattleResultStats__setColumns", 
    "_BattleResultStats__setStatusPlatoonRequestSent", 
    "_BattleResultStats__updateView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addEventListeners", 
    "_finalize", 
    "_onLoading", 
    "_onMembersSquadUpdate", 
    "_onSentInviteListModified", 
    "_onUserActionReceived", 
    "_onUserStatusUpdated", 
    "_removeEventListeners", 
    "_removeFromBlacklist", 
    "_sendFriendRequest", 
    "_sendPlatoonInvitation", 
    "battleResults", 
    "createContextMenu", 
    "lobbyContext", 
    "lsCtrl", 
    "platoonCtrl", 
    "prbInvites", 
    "proto", 
    "usersStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__checkFriendOnDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__checkUserStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isPlayerInIgnoreList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isRequestFriendSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isRequestSquadSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__makeTeamMemberModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, playerVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__setColumns

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__setStatusPlatoonRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__updateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._addEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onMembersSquadUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onSentInviteListModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._removeEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._removeFromBlacklist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._sendFriendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._sendPlatoonInvitation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.battle_result_view.BattleResultStats.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultStats"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_BattleResultView__arenaUniqueID", 
    "_BattleResultView__bonusCache", 
    "_BattleResultView__checkLootBox", 
    "_BattleResultView__fillCommonInfo", 
    "_BattleResultView__fillPlayerInfo", 
    "_BattleResultView__fillRewardsInfo", 
    "_BattleResultView__fillViewModel", 
    "_BattleResultView__filterBonuses", 
    "_BattleResultView__geProgressPointsCountFromTokens", 
    "_BattleResultView__getCreditsBonus", 
    "_BattleResultView__getDailyProgressPoints", 
    "_BattleResultView__getLeaderboardPosition", 
    "_BattleResultView__getPersonalVO", 
    "_BattleResultView__getProgressPointsBonus", 
    "_BattleResultView__getQuestBonuses", 
    "_BattleResultView__idGen", 
    "_BattleResultView__playVoiceover", 
    "_BattleResultView__tooltipCtx", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "battleResults", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "eventBattlesController", 
    "itemsCache", 
    "lobbyContext", 
    "lsArtifactsCtrl", 
    "lsCtrl", 
    "lsDifficultyMissionsCtrl", 
    "questsCache", 
    "settingsCore", 
    "viewModel"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.base_view.BaseView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__checkLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerInfo, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillRewardsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__filterBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__geProgressPointsCountFromTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getDailyProgressPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getLeaderboardPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, players, personal, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getPersonalVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getProgressPointsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getQuestBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__playVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "battleInfo", 
    "getBattleInfoType", 
    "getCompletedMissions", 
    "getCurrentPhase", 
    "getDifficultyLevel", 
    "getIsWin", 
    "getNewRecord", 
    "getPhasesCount", 
    "getPlayerInfoType", 
    "getRewards", 
    "getRewardsType", 
    "getTime", 
    "onClose", 
    "playerInfo", 
    "setCompletedMissions", 
    "setCurrentPhase", 
    "setDifficultyLevel", 
    "setIsWin", 
    "setNewRecord", 
    "setPhasesCount", 
    "setRewards", 
    "setTime"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getCurrentPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getIsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getNewRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getPhasesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getPlayerInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.playerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setCurrentPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setIsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setNewRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setPhasesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultWindow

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

### last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getLabel", 
    "getName", 
    "getOverlayType", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getUserName", 
    "getValue", 
    "setIcon", 
    "setLabel", 
    "setName", 
    "setOverlayType", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setUserName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.Currency"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.Currency"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.Currency"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.DifficultyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.DifficultyState.VALUE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.DifficultyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_DifficultyTooltipView__completedMissions", 
    "_DifficultyTooltipView__difficulty", 
    "_DifficultyTooltipView__isHangar", 
    "_DifficultyTooltipView__isLocked", 
    "_DifficultyTooltipView__state", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip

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

### last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.battle_result_view.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.battle_result_view.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.battle_result_view.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

### last_stand.gui.impl.lobby.battle_result_view.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.battle_result_view.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.battle_result_view.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.addArenaIDToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMissionByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMissionIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.isArenaIDInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.missionsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSQuestsUICache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILSQuestsUICache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBonus", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.LS_VEHILCE_DAILY_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_vehicle_daily_quest:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.LastStandVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALLY_1_TANKS_LEFT", 
    "ALLY_2_TANKS_LEFT", 
    "ALLY_3_TANKS_LEFT", 
    "ALLY_4_TANKS_LEFT", 
    "BATTLE_STARTED", 
    "LOSE", 
    "ONE_MINUTE_LEFT", 
    "PLAYER_DEAD", 
    "WAVE_2_STARTED", 
    "WAVE_3_STARTED", 
    "WAVE_4_STARTED", 
    "WAVE_5_STARTED", 
    "WAVE_FINISHED", 
    "WIN", 
    "getAllyTanksLeftVO", 
    "getWaveStartedVO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.LastStandVO.getAllyTanksLeftVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliesAliveCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.LastStandVO"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.battle_result_view.LastStandVO.getWaveStartedVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, phase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.LastStandVO"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.PBS_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_pbs_screen_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.PBS_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_pbs_screen_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.PLAYER_TEAM_RESULT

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PointsTooltipView__ctx", 
    "_PointsTooltipView__isPostBattle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.R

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

### last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TeamMemberBanType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BANNED", 
    "NOTBANNED", 
    "WARNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TeamMemberBanType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.TeamMemberBanType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.TokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.TokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.TokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.TokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.TokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.battle_result_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings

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

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.battle_result_view.WindowFlags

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

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl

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

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.WindowImpl"
}

### last_stand.gui.impl.lobby.battle_result_view._R_BACKPORT_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view._R_POINTS_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

154844

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.getBonusPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.getFormattedMissionsList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionsIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.getImgName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.getLSBattleResultAwardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.battle_result_view.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.battle_result_view.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.battle_result_view.showLootBoxMainViewInQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

## Relationships

- last_stand.gui.impl.lobby.battle_result_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view - **IMPORTS** -> WWISE (Runtime module namespace reference)
- last_stand.gui.impl.lobby.battle_result_view.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.TokensBonus.getTokens (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.TokensBonus.getCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.TokensBonus.formatValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.TokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **INHERITS** -> last_stand.gui.impl.lobby.base_view.BaseView (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__geProgressPointsCountFromTokens (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getCreditsBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__checkLootBox (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getPersonalVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillRewardsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__playVoiceover (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getDailyProgressPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getProgressPointsBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__filterBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__fillCommonInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getLeaderboardPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultView._BattleResultView__getQuestBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.requestResults (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.postResult (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isPlayerInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isFriend (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onUserStatusUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__checkUserStatusUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isRequestFriendSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._removeEventListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._sendFriendRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onUserActionReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isRequestSquadSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__setStatusPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__makeTeamMemberModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onMembersSquadUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__canCreateSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._addEventListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__onStatusChangedContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__checkFriendOnDelay (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._sendPlatoonInvitation (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats.prbInvites (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._onSentInviteListModified (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__updateView (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._removeFromBlacklist (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__setColumns (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultStats._BattleResultStats__isPlayerInIgnoreList (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.DifficultyTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.Currency - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.Currency - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.Currency - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.Currency.convertExternal (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.DifficultyState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.DifficultyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.DifficultyState.VALUE (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.TeamMemberBanType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.TeamMemberBanType - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.TeamMemberBanType._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.setIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BonusItemViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ViewFlags - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.IEventBattlesController.isFrozen (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- last_stand.gui.impl.lobby.battle_result_view.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILSQuestsUICache - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.clearStorages (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.isReady (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.revertSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.applySetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.applyStorages (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.packSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.serverSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.previewSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.getSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.storages (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.options (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.applySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BaseView._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.LSBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.PointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.battle_result_view.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.range - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.range.count (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.range - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.range.index (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.range - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.range.stop (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.range - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.range.start (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.range - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.range.step (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.range - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.range._newrange__getitem_slice (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.LastStandVO - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.LastStandVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.LastStandVO.getAllyTanksLeftVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.LastStandVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.LastStandVO.getWaveStartedVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getBattleInfoType (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setNewRecord (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getNewRecord (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setIsWin (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.battleInfo (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.playerInfo (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getPhasesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setPhasesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getIsWin (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getCurrentPhase (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.setCurrentPhase (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getPlayerInfoType (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.BattleResultViewModel.getRewardsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)