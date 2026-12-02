# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter
- **Objects:** 266
- **Updated:** 2026-12-02 10:57:46

## Objects

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AllQuestsDoneTooltip", 
    "BRDailyQuestUIDataPacker", 
    "BattleRoayaleQuestsPresenter", 
    "BattleRoyaleOverlapCtrlMixin", 
    "BattleRoyaleProgressionQuestTooltip", 
    "EventInfoModel", 
    "IBRProgressionOnTokensController", 
    "IBattleResultsService", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "IHangarSpace", 
    "ONE_DAY", 
    "QuestsListModel", 
    "R", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "findFirst", 
    "getBonusPacker", 
    "getLastSeenQuestData", 
    "needToUpdateQuestsInModel", 
    "packMissionItem", 
    "packQuestBonuses", 
    "setLastSeenQuestData", 
    "showProgressionView", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip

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
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRDailyQuestUIDataPacker__resolveQuestIcon", 
    "_packBonuses", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoayaleQuestsPresenter__battleResults", 
    "_BattleRoayaleQuestsPresenter__battleRoyale", 
    "_BattleRoayaleQuestsPresenter__brProgression", 
    "_BattleRoayaleQuestsPresenter__eventsCache", 
    "_BattleRoayaleQuestsPresenter__getAvailability", 
    "_BattleRoayaleQuestsPresenter__getQuests", 
    "_BattleRoayaleQuestsPresenter__getTimeLeft", 
    "_BattleRoayaleQuestsPresenter__handleBattleResultsPosted", 
    "_BattleRoayaleQuestsPresenter__hangarSpace", 
    "_BattleRoayaleQuestsPresenter__initModel", 
    "_BattleRoayaleQuestsPresenter__onMarkAsViewed", 
    "_BattleRoayaleQuestsPresenter__onMissionClick", 
    "_BattleRoayaleQuestsPresenter__onProgressSettingsChanged", 
    "_BattleRoayaleQuestsPresenter__onSpaceCreate", 
    "_BattleRoayaleQuestsPresenter__onSyncCompleted", 
    "_BattleRoayaleQuestsPresenter__onVehicleLoaded", 
    "_BattleRoayaleQuestsPresenter__refresh", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onLoading", 
    "_rawUpdate", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusableInfo, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleProgressionQuestTooltip__battleRoyale", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController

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

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService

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

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController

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

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives, Vehicles

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Camera and View, Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getQuests", 
    "getQuestsType", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.R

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

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.getLastSeenQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.needToUpdateQuestsInModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, questsInModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.packMissionItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.setLastSeenQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID, questData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.showProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeTab=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDateTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getTimerMsg (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getTillTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.setQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuestsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getResultsVO (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestResults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.postResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.space (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.destroy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.inited (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)