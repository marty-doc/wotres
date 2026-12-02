# battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:43

## Objects

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Any", 
    "BREvents", 
    "BRSections", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BattlePassProgress", 
    "BattleResultViewModel", 
    "BattleResultsEnv", 
    "BattleRewardItemModel", 
    "BattleRoyaleBattleResultsView", 
    "BattleRoyaleBattleResultsWindow", 
    "BattleRoyalePlatoonEvent", 
    "BattleRoyaleSubMode", 
    "BattleType", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "Dict", 
    "EVENT_BUS_SCOPE", 
    "HANGAR_HEADER_QUESTS", 
    "IBRProgressionOnTokensController", 
    "IBattleResultsService", 
    "IBattleRoyaleController", 
    "IConnectionManager", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IPrbListener", 
    "LeaderboardConstants", 
    "MessengerStorageDescriptor", 
    "OrderedDict", 
    "PlaceModel", 
    "R", 
    "RewardCurrencyTooltipView", 
    "RowModel", 
    "SoftException", 
    "SoundGroups", 
    "StatItemModel", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "TooltipConstantsModel", 
    "UsersStorage", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_BATTLE_REWARD_TYPES", 
    "_BR_POINTS_ICON", 
    "_HIDDEN_BONUSES_WITH_ZERO_VALUES", 
    "_INVALID_PREBATTLE_ID", 
    "_THE_BEST_PLACE", 
    "_TOURNAMENT_ARENA_BONUS_TYPES", 
    "absolute_import", 
    "backport", 
    "createContextMenuData", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "first", 
    "parseTokenBonusCount", 
    "setEventInfo", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.getSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSoundPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BRSections

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "BATTLE_PASS", 
    "BONUSES", 
    "BR_AWARD_TOKENS", 
    "COMMON", 
    "FINANCE", 
    "FINANCE_PREM", 
    "FINISH_REASON", 
    "IN_BATTLE", 
    "LEADERBOARD", 
    "PERSONAL", 
    "PROGRESS", 
    "REWARDS", 
    "STATS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportTooltipWindow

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getEventInfoType", 
    "getLeaderboardLobbyModelType", 
    "getMapName", 
    "getPersonalResultsType", 
    "leaderboardLobbyModel", 
    "personalResults", 
    "setMapName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.battle_royale.battle_results.br_base_view_model.BrBaseViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getLeaderboardLobbyModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getPersonalResultsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.leaderboardLobbyModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.personalResults

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.setMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "_BattleRoyaleBattleResultsView__ally", 
    "_BattleRoyaleBattleResultsView__arenaBonusType", 
    "_BattleRoyaleBattleResultsView__arenaUniqueID", 
    "_BattleRoyaleBattleResultsView__battleResults", 
    "_BattleRoyaleBattleResultsView__brController", 
    "_BattleRoyaleBattleResultsView__brProgressionController", 
    "_BattleRoyaleBattleResultsView__connectionMgr", 
    "_BattleRoyaleBattleResultsView__data", 
    "_BattleRoyaleBattleResultsView__getAchievementTooltipParameters", 
    "_BattleRoyaleBattleResultsView__getBattlePassPointsTotal", 
    "_BattleRoyaleBattleResultsView__getBonusTooltipParameters", 
    "_BattleRoyaleBattleResultsView__getBrProgressionTokenCount", 
    "_BattleRoyaleBattleResultsView__getEarnedRewards", 
    "_BattleRoyaleBattleResultsView__getFinancialData", 
    "_BattleRoyaleBattleResultsView__getFinishReason", 
    "_BattleRoyaleBattleResultsView__getQuestsTooltipParameters", 
    "_BattleRoyaleBattleResultsView__getStats", 
    "_BattleRoyaleBattleResultsView__getTooltipParametersCreator", 
    "_BattleRoyaleBattleResultsView__hasPremium", 
    "_BattleRoyaleBattleResultsView__isCommander", 
    "_BattleRoyaleBattleResultsView__isObserverResult", 
    "_BattleRoyaleBattleResultsView__isSquadMode", 
    "_BattleRoyaleBattleResultsView__isTournament", 
    "_BattleRoyaleBattleResultsView__lobbyContext", 
    "_BattleRoyaleBattleResultsView__normalizeTooltipID", 
    "_BattleRoyaleBattleResultsView__onBattlePassClick", 
    "_BattleRoyaleBattleResultsView__onInviteToPlatoonClick", 
    "_BattleRoyaleBattleResultsView__onLeavedPlatoon", 
    "_BattleRoyaleBattleResultsView__parseProgressionTokenCount", 
    "_BattleRoyaleBattleResultsView__platoonCtrl", 
    "_BattleRoyaleBattleResultsView__setBattleRewards", 
    "_BattleRoyaleBattleResultsView__setBattleRewardsWithPremium", 
    "_BattleRoyaleBattleResultsView__setCommonInfo", 
    "_BattleRoyaleBattleResultsView__setCompletedQuests", 
    "_BattleRoyaleBattleResultsView__setFinishResult", 
    "_BattleRoyaleBattleResultsView__setIsPlatoonWindowOpen", 
    "_BattleRoyaleBattleResultsView__setLeaderboard", 
    "_BattleRoyaleBattleResultsView__setMapName", 
    "_BattleRoyaleBattleResultsView__setPersonalResult", 
    "_BattleRoyaleBattleResultsView__setPlayerBattleTypeStatus", 
    "_BattleRoyaleBattleResultsView__setStats", 
    "_BattleRoyaleBattleResultsView__setUserName", 
    "_BattleRoyaleBattleResultsView__squadCreatedByInvite", 
    "_BattleRoyaleBattleResultsView__tooltipParametersCreator", 
    "_BattleRoyaleBattleResultsView__tooltipsData", 
    "_BattleRoyaleBattleResultsView__update", 
    "_BattleRoyaleBattleResultsView__updateBattlePass", 
    "_BattleRoyaleBattleResultsView__updateSquadState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onLoading", 
    "arenaUniqueID", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "usersStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getAchievementTooltipParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBonusTooltipParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getQuestsTooltipParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isSquadMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewardsWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPlayerBattleTypeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsWindow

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyalePlatoonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LEAVED_PLATOON"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PLATOON", 
    "RANDOMPLATOON", 
    "SOLO", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.EVENT_BUS_SCOPE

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.HANGAR_HEADER_QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LIST_TYPE_BR_PLATOON", 
    "LIST_TYPE_BR_SOLO", 
    "ROW_TYPE_BR_ENEMY", 
    "ROW_TYPE_BR_PLATOON", 
    "ROW_TYPE_BR_PLAYER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getIsSquadMode", 
    "getPlace", 
    "getPlayersList", 
    "getPlayersListType", 
    "setIsSquadMode", 
    "setPlace", 
    "setPlayersList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getIsSquadMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setIsSquadMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlayersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.R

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RewardCurrencyTooltipView__battleResults", 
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

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAnonymizerNick", 
    "getType", 
    "getUserType", 
    "setAnonymizerNick", 
    "setType", 
    "user"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getAnonymizerNick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setAnonymizerNick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.user

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCurrentValue", 
    "getMaxValue", 
    "getType", 
    "getWreathImage", 
    "setCurrentValue", 
    "setMaxValue", 
    "setType", 
    "setWreathImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getWreathImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setWreathImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACHIEVEMENT_TOOLTIP", 
    "BONUS_TOOLTIP", 
    "QUEST_COMPLETE_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowFlags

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view._BR_POINTS_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

142004

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view._INVALID_PREBATTLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view._THE_BEST_PLACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.parseTokenBonusCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.keys (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iteritems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.pop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.move_to_end (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.popitem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.copy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iterkeys (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.fromkeys (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.setdefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.items (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.values (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.itervalues (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSound (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.getSoundObject (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSoundPos (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setCurrentValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setWreathImage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setMaxValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getWreathImage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getMaxValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getCurrentValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.HANGAR_HEADER_QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict._gorg (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isConnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserName (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.areaID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.loginName (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.disconnect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.url (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.availableHosts (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.databaseID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isStandalone (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleSubMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setAnonymizerNick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getAnonymizerNick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getUserType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.user (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getIsSquadMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersListType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlayersList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setIsSquadMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.destroyUI (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInQueue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.startSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getChannelController (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPermissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getQueueType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.stopPrbListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbEntity (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbDispatcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.startPrbListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestResults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.postResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getEmptyGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.reduce (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.all (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroupsDict (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupEmpty (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getServerRevKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeTags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.markAsBreaker (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getOpenedGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setOpenedGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setClanMembersList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clearBreakers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isClanMember (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUserGuiType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getCachedData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._setCachedData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.switch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupExists (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addEmptyGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **INHERITS** -> gui.impl.gen.view_models.views.battle_royale.battle_results.br_base_view_model.BrBaseViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getPersonalResultsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.personalResults (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getLeaderboardLobbyModelType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getMapName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.leaderboardLobbyModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.setMapName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyalePlatoonEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor.get (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BRSections - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getAchievementTooltipParameters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateSquadState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setMapName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBonusTooltipParameters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getQuestsTooltipParameters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPlayerBattleTypeStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateBattlePass (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setUserName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewardsWithPremium (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isSquadMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onInviteToPlatoonClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onLeavedPlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__normalizeTooltipID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getFinishReason (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getTooltipParametersCreator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isTournament (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setCommonInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setLeaderboard (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getFinancialData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__parseProgressionTokenCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setIsPlatoonWindowOpen (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isCommander (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getEarnedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBattlePassPointsTotal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.arenaUniqueID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setFinishResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setCompletedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__hasPremium (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPersonalResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onBattlePassClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBrProgressionTokenCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onClosed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onMinimize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.center (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.area (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.move (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.cascade (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.windowModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.setValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.getValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getFreePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setChapterState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getCurrentLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setEarnedPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getBattlePassState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getEarnedPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getProgressionState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getMaxPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setHasExtra (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setProgressionState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setBattlePassState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getCurrentLevelPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getChapterState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setSeasonNum (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setIsBattlePassPurchased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setChapterID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getSeasonNum (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getIsBattlePassPurchased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getHasExtra (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getChapterID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setCurrentLevelPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setFreePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setMaxPoints (Runtime class dictionary)