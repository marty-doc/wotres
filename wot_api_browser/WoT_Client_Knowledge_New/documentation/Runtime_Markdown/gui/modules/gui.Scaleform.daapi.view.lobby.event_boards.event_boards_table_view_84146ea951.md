# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:20

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "BigWorld", 
    "EVENTBOARDS_ALIASES", 
    "EVENT_BOARDS", 
    "EVENT_BUS_SCOPE", 
    "EventBoardsAwardGroup", 
    "EventBoardsMaintenance", 
    "EventBoardsPagination", 
    "EventBoardsTableView", 
    "EventBoardsTableViewMeta", 
    "EventSettings", 
    "IConnectionManager", 
    "IEventBoardController", 
    "IItemsCache", 
    "LeaderBoard", 
    "LeaderboardData", 
    "LobbySubView", 
    "MyInfo", 
    "ONE_MINUTE", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "TOOLTIPS", 
    "_es", 
    "_ms", 
    "_psr", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "formatErrorTextWithIcon", 
    "formatUpdateTime", 
    "g_eventBus", 
    "getFullName", 
    "getStatusCountStyle", 
    "getStatusTitleStyle", 
    "icons", 
    "makeAwardGroupDataTooltipVO", 
    "makeCantJoinReasonTextVO", 
    "makeEventBoardsTableDataVO", 
    "makeEventBoardsTableViewStatusVO", 
    "makeParameterTooltipVO", 
    "makeTableHeaderVO", 
    "makeTableViewBackgroundVO", 
    "makeTableViewHeaderVO", 
    "makeTooltip", 
    "namedtuple", 
    "partial", 
    "text_styles", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENTBOARDS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AWARD_STRIPE_RENDERER", 
    "BASE_PLAYER_AWARD_RENDERER", 
    "BASE_PLAYER_BATTLE_RENDERER", 
    "EVENTBOARDS_AWARD_RENDERER_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_LINKAGE", 
    "EVENTBOARDS_DETAILS_AWARDS_VIEW", 
    "EVENTBOARDS_DETAILS_BATTLE_ALIAS", 
    "EVENTBOARDS_DETAILS_BATTLE_LINKAGE", 
    "EVENTBOARDS_DETAILS_BATTLE_VIEW", 
    "EVENTBOARDS_DETAILS_BROWSER_ALIAS", 
    "EVENTBOARDS_DETAILS_BROWSER_LINKAGE", 
    "EVENTBOARDS_DETAILS_BROWSER_VIEW", 
    "EVENTBOARDS_DETAILS_CONTAINER_VIEW", 
    "EVENTBOARDS_DETAILS_VEHICLES_ALIAS", 
    "EVENTBOARDS_DETAILS_VEHICLES_LINKAGE", 
    "EVENTBOARDS_DETAILS_VEHICLES_VIEW", 
    "RESULT_FILTER_POPOVER_ALIAS", 
    "RESULT_FILTER_POPOVER_VEHICLES_ALIAS", 
    "TOP_PLAYER_AWARD_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 275, 
  "attribute_names": [
    "AWARDS_CLASS_AT_SPG", 
    "AWARDS_CLASS_HEAVYTANK", 
    "AWARDS_CLASS_LIGHTTANK", 
    "AWARDS_CLASS_MEDIUMTANK", 
    "AWARDS_CLASS_SPG", 
    "AWARDS_LEVEL", 
    "AWARDS_NATION_CHINA", 
    "AWARDS_NATION_CZECH", 
    "AWARDS_NATION_FRANCE", 
    "AWARDS_NATION_GERMANY", 
    "AWARDS_NATION_JAPAN", 
    "AWARDS_NATION_POLAND", 
    "AWARDS_NATION_SWEDEN", 
    "AWARDS_NATION_UK", 
    "AWARDS_NATION_USA", 
    "AWARDS_NATION_USSR", 
    "AWARDS_TOOLTIP_CLASS", 
    "AWARDS_TOOLTIP_LEVEL", 
    "AWARDS_TOOLTIP_NATION", 
    "AWARDS_VEHICLE", 
    "BADGESGROUP_TOOLTIP_HEADER", 
    "BADGE_TOOLTIP_DESCRIPTION", 
    "BLOCK_AWARD", 
    "BLOCK_OBJECTIVE", 
    "BLOCK_TASK", 
    "BUTTON_AWARDS", 
    "BUTTON_AWARDS_TOOLTIP", 
    "BUTTON_REGULATIONS", 
    "BUTTON_REGULATIONS_TOOLTIP", 
    "CONDITION_BATTLETYPE_RANDOM", 
    "CONDITION_BATTLETYPE_RANKED", 
    "CONDITION_BATTLETYPE_SQUADALLOWED", 
    "CONDITION_BATTLETYPE_SQUADNOTALLOWED", 
    "CONDITION_PRIMETIME_ANY", 
    "CONDITION_PRIMETIME_CHOSEN", 
    "CONDITION_VEHICLE_CHOSEN", 
    "CONDITION_VEHICLE_EXIST", 
    "CONDITION_VEHICLE_MISSING", 
    "CONDITION_VEHICLE_SINGLE", 
    "EXCEL_AWARD_TITLE", 
    "EXCEL_BTNCLOSE", 
    "EXCEL_GROUP_TITLE", 
    "EXCEL_HEADER_REASON_BATTLESLEFT", 
    "EXCEL_NODATA", 
    "EXCEL_PARTICIPATE_JOIN", 
    "EXCEL_PARTICIPATE_NOTPARTICIPATED", 
    "EXCEL_SUBHEADER", 
    "HEADER_PARTICIPATE_BUTTON_JOIN", 
    "HEADER_PARTICIPATE_BUTTON_LEAVE", 
    "HEADER_PARTICIPATE_FINISHED", 
    "HEADER_PARTICIPATE_NOTSTARTED", 
    "HEADER_PARTICIPATE_REASON_BYAGE", 
    "HEADER_PARTICIPATE_REASON_CANTJOIN", 
    "HEADER_PARTICIPATE_REASON_LEFTEVENT", 
    "HEADER_PARTICIPATE_STARTED", 
    "HEADER_TIMER", 
    "MAINTENANCE_BODY", 
    "MAINTENANCE_TITLE", 
    "MAINTENANCE_UPDATE", 
    "NOTIFICATION_BUTTONS_DETAILS", 
    "NOTIFICATION_EVENTFINISHED_BODY", 
    "NOTIFICATION_EVENTFINISHED_HEADER", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_CONDITIONSFAILED_BODY", 
    "NOTIFICATION_EVENTJOIN_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTSTARTED_BODY", 
    "NOTIFICATION_EVENTSTARTED_HEADER", 
    "NOTIFICATION_UNKNOWNERROR_BODY", 
    "ORDERS_TITLE", 
    "POPOVER_BUTTONS_CANCEL", 
    "POPOVER_BUTTONS_RATING", 
    "POPOVER_BUTTONS_SELECT", 
    "POPOVER_NOVEHICLES", 
    "POPOVER_RESETFILTER", 
    "POPOVER_TITLE", 
    "POPOVER_TITLE_VEHICLE", 
    "POPOVER_TOOLTIP_CLASS", 
    "POPOVER_TOOLTIP_LEVEL", 
    "POPOVER_TOOLTIP_NATION", 
    "SERVER_LIST", 
    "SERVER_NOSUITABLE_BODY", 
    "SERVER_NOSUITABLE_HEADER", 
    "SERVER_NOSUITABLE_SERVER", 
    "STATUS_BESTRESULTS_MANY", 
    "STATUS_BESTRESULTS_ONE", 
    "STATUS_CANTJOIN_NOTAVAILABLE", 
    "STATUS_CANTJOIN_REASON_BANNED", 
    "STATUS_CANTJOIN_REASON_BYAGE", 
    "STATUS_CANTJOIN_REASON_BYBATTLESCOUNT", 
    "STATUS_CANTJOIN_REASON_BYWINRATEHIGH", 
    "STATUS_CANTJOIN_REASON_BYWINRATELOW", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_MANY", 
    "STATUS_CANTJOIN_REASON_MORETHANONE", 
    "STATUS_CANTJOIN_REASON_OUTOFRATING", 
    "STATUS_CANTJOIN_REASON_SPECIAL", 
    "STATUS_CANTJOIN_REASON_VEHICLESMISSING", 
    "STATUS_PARTICIPATE_CANTJOIN", 
    "STATUS_PARTICIPATE_NEEDMOREBATTLES", 
    "STATUS_PARTICIPATE_NOTPARTICIPATED", 
    "SUMMARY_AVERAGEDAMAGE", 
    "SUMMARY_AVERAGEDAMAGEASSISTED", 
    "SUMMARY_AVERAGEXP", 
    "SUMMARY_BATTLES", 
    "SUMMARY_DAMAGE", 
    "SUMMARY_DAMAGEASSIST", 
    "SUMMARY_DAMAGEBLOCKED", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_AWARD", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_GROUP", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_POSITION", 
    "SUMMARY_DESCRIPTION_MAX_CLASS", 
    "SUMMARY_DESCRIPTION_MAX_ENUM", 
    "SUMMARY_DESCRIPTION_MAX_LEVEL", 
    "SUMMARY_DESCRIPTION_MAX_NATION", 
    "SUMMARY_DESCRIPTION_MAX_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMN_NATION", 
    "SUMMARY_DESCRIPTION_SUMN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMSEQN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUM_CLASS", 
    "SUMMARY_DESCRIPTION_SUM_ENUM", 
    "SUMMARY_DESCRIPTION_SUM_LEVEL", 
    "SUMMARY_DESCRIPTION_SUM_NATION", 
    "SUMMARY_DESCRIPTION_SUM_VEHICLE", 
    "SUMMARY_DESTROYEDVEHICLES", 
    "SUMMARY_FIGHTINSQUAAD", 
    "SUMMARY_FIGHTNOTINSQUAAD", 
    "SUMMARY_ORIGINALXP", 
    "SUMMARY_PARAM_ALL_ENUM", 
    "SUMMARY_PARAM_MAX_DAMAGEASSISTED", 
    "SUMMARY_PARAM_MAX_DAMAGEDEALT", 
    "SUMMARY_PARAM_MAX_ORIGINALXP", 
    "SUMMARY_PARAM_MAX_XP", 
    "SUMMARY_PARAM_SUMALL_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMALL_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMALL_ORIGINALXP", 
    "SUMMARY_PARAM_SUMALL_WINS", 
    "SUMMARY_PARAM_SUMALL_XP", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMMSEQN_XP", 
    "SUMMARY_PARAM_SUMN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMN_XP", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMSEQN_XP", 
    "SUMMARY_POSITION", 
    "SUMMARY_RESULT_DRAW", 
    "SUMMARY_RESULT_ENUM", 
    "SUMMARY_RESULT_LOSS", 
    "SUMMARY_RESULT_WIN", 
    "SUMMARY_STATUS", 
    "SUMMARY_WINRATE", 
    "TABLE_HEADER_PLAYER", 
    "TABLE_HEADER_POSITION", 
    "TABLE_SELECTPARTICIPATEBTN", 
    "TABLE_SELECTRATINGBTN", 
    "TABLE_SELECTREGISTRATIONBTN", 
    "TABLE_STRIPE_ALL_TITLE_ENUM", 
    "TABLE_STRIPE_BRONZE_TITLE", 
    "TABLE_STRIPE_GOLDCUSTOM_TITLE", 
    "TABLE_STRIPE_GOLD_TITLE", 
    "TABLE_STRIPE_IRON_TITLE", 
    "TABLE_STRIPE_SILVER_TITLE", 
    "TABLE_STRIPE_WOOD_TITLE", 
    "TASK_EVENTTYPE_ALL", 
    "TASK_EVENTTYPE_CLASS", 
    "TASK_EVENTTYPE_ENUM", 
    "TASK_EVENTTYPE_LEVEL", 
    "TASK_EVENTTYPE_NATION", 
    "TASK_EVENTTYPE_VEHICLE", 
    "TASK_OBJECTIVE_ALL_ENUM", 
    "TASK_OBJECTIVE_MAX_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_MAX_DAMAGEDEALT", 
    "TASK_OBJECTIVE_MAX_ORIGINALXP", 
    "TASK_OBJECTIVE_MAX_XP", 
    "TASK_OBJECTIVE_SUM_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_SUM_DAMAGEDEALT", 
    "TASK_OBJECTIVE_SUM_ORIGINALXP", 
    "TASK_OBJECTIVE_SUM_WINS", 
    "TASK_OBJECTIVE_SUM_XP", 
    "TASK_OBJPARAM_DAMAGEASSISTED", 
    "TASK_OBJPARAM_DAMAGEDEALT", 
    "TASK_OBJPARAM_ORIGINALXP", 
    "TASK_OBJPARAM_WINS", 
    "TASK_OBJPARAM_XP", 
    "TASK_SELECTION_ENUM", 
    "TASK_SELECTION_MAX", 
    "TASK_SELECTION_SUMALL", 
    "TASK_SELECTION_SUMMSEQN", 
    "TASK_SELECTION_SUMN", 
    "TASK_SELECTION_SUMSEQN", 
    "TIME_DAY_ENUM", 
    "TIME_DAY_TODAY", 
    "TIME_DAY_TOMORROW", 
    "TIME_DAY_YESTERDAY", 
    "TIME_EVENTFINISHED", 
    "TIME_PERIOD_DAY", 
    "TIME_PERIOD_ENUM", 
    "TIME_PERIOD_HOUR", 
    "TIME_PERIOD_MINUTE", 
    "TIME_TIMETO_END", 
    "TIME_TIMETO_ENDREGISTRATION", 
    "TIME_TIMETO_START", 
    "TOOLTIP_AWARDICON", 
    "TOOLTIP_TOP_AMOUNT_ENUM", 
    "TOOLTIP_TOP_AMOUNT_ORIGINALXP", 
    "TOOLTIP_TOP_AMOUNT_XP", 
    "TOOLTIP_TOP_DESCRIPTION_ALL_ENUM", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_DAMAGEASSISTED", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_DAMAGEDEALT", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_ORIGINALXP", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_XP", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_DAMAGEASSISTED", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_DAMAGEDEALT", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_ORIGINALXP", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_WINS", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_XP", 
    "TOOLTIP_TOP_NOREWARDGROUP", 
    "TOOLTIP_TOP_REWARDGROUP", 
    "TOP_AVERAGEXP", 
    "TOP_PARTICIPATION_NOTFULL", 
    "TOP_PARTICIPATION_NOTINTOP", 
    "TOP_PARTICIPATION_NOTPARTICIPATED", 
    "TOP_POSITION", 
    "TOP_REASON_NOTFULL", 
    "VEHICLES_LEVEL", 
    "VEHICLES_TOOLTIP_CLASS", 
    "VEHICLES_TOOLTIP_LEVEL", 
    "VEHICLES_TOOLTIP_NATION", 
    "VEHICLES_VEHICLE", 
    "VEHICLES_VEHICLE_TOOLTIP", 
    "summary_description_max", 
    "summary_description_sum", 
    "summary_description_sumn", 
    "summary_description_sumseqn", 
    "summary_param_all", 
    "summary_result", 
    "table_stripe_all_title", 
    "task_eventtype", 
    "task_objective_all", 
    "task_selection", 
    "time_day", 
    "time_period", 
    "tooltip_top_amount", 
    "tooltip_top_description_all"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumseqn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_param_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.table_stripe_all_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_eventtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_objective_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_day

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_period

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_amount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_description_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setActiveRewardGroup", 
    "showGroup"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.setActiveRewardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.showGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "MAX_AWARD_GROUPS", 
    "MAX_CATEGORY", 
    "MIN_CATEGORY", 
    "MY_RANK", 
    "TOP_POSITION_RANK", 
    "_EventBoardsTableView__calculateRewardCategories", 
    "_EventBoardsTableView__cleanUp", 
    "_EventBoardsTableView__fetchEventData", 
    "_EventBoardsTableView__fetchLeaderboardPageData", 
    "_EventBoardsTableView__fetchMyLeaderboardInfo", 
    "_EventBoardsTableView__getCategoryByRank", 
    "_EventBoardsTableView__getMyPosition", 
    "_EventBoardsTableView__getPositionByRank", 
    "_EventBoardsTableView__moveToMyPlace", 
    "_EventBoardsTableView__onViewLoaded", 
    "_EventBoardsTableView__scrollToRank", 
    "_EventBoardsTableView__setMaintenance", 
    "_EventBoardsTableView__setPlayerData", 
    "_EventBoardsTableView__setWaiting", 
    "_EventBoardsTableView__updateHeader", 
    "_EventBoardsTableView__updatePage", 
    "_EventBoardsTableView__updateRewardCategoriesPlayers", 
    "_EventBoardsTableView__updateStatus", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "changeLeaderboard", 
    "closeView", 
    "eventData", 
    "eventsController", 
    "getEventID", 
    "itemsCache", 
    "leaderboardID", 
    "onRefresh", 
    "onShowRewardCategory", 
    "onStepPage", 
    "participateStatusClick", 
    "playerClick", 
    "setMyPlace", 
    "showNextAward"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.EventBoardsTableViewMeta.EventBoardsTableViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__calculateRewardCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardGroups, leaderboardViewSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchEventData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchLeaderboardPageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getCategoryByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getMyPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getPositionByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__moveToMyPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__scrollToRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updatePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateRewardCategoriesPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardCategories, rewards, excelItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.changeLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.eventData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.leaderboardID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onShowRewardCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onStepPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.participateStatusClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.playerClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.setMyPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.showNextAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "as_setAwardsStripesS", 
    "as_setBackgroundS", 
    "as_setEmptyDataS", 
    "as_setHeaderDataS", 
    "as_setMaintenanceS", 
    "as_setMyPlaceS", 
    "as_setMyPlaceTooltipS", 
    "as_setMyPlaceVisibleS", 
    "as_setScrollPosS", 
    "as_setStatusDataS", 
    "as_setStatusVisibleS", 
    "as_setTableDataS", 
    "as_setTableHeaderDataS", 
    "as_setWaitingS", 
    "closeView", 
    "participateStatusClick", 
    "playerClick", 
    "setMyPlace", 
    "showNextAward"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setAwardsStripesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setEmptyDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMaintenanceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, message1, message2, buttonLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setScrollPosS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, centered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.participateStatusClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.playerClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.setMyPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.showNextAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "EVENT_DAYS_LEFT_TO_START", 
    "EVENT_FINISHED_DURATION", 
    "EVENT_STARTED_DURATION_PERCENTAGE", 
    "EVENT_TO_END_DATA_DURATION_PERCENTAGE", 
    "_CUSTOM_UI_BATTLE_TYPES", 
    "_EventSettings__getImage", 
    "_EventSettings__makeLeaderboards", 
    "_EventSettings__mapping", 
    "_EventSettings__onImageReceive", 
    "_EventSettings__prefetchImages", 
    "_EventSettings__requestImage", 
    "getAvailableServers", 
    "getBattleType", 
    "getCardinality", 
    "getDistance", 
    "getEndDate", 
    "getEndDateTs", 
    "getEventID", 
    "getFormattedRemainingTime", 
    "getImages", 
    "getIsSquadAllowed", 
    "getKeyArtBig", 
    "getKeyArtSmall", 
    "getLeaderboard", 
    "getLeaderboardID", 
    "getLeaderboardViewSize", 
    "getLeaderboards", 
    "getLimits", 
    "getManual", 
    "getMethod", 
    "getName", 
    "getObjectiveParameter", 
    "getPageSize", 
    "getParticipantsFreezeDeadline", 
    "getParticipantsFreezeDeadlineTs", 
    "getPrimeTimes", 
    "getPromoBonuses", 
    "getPublishDate", 
    "getRewardingDate", 
    "getRewardsByRank", 
    "getStartDate", 
    "getStartDateTs", 
    "getType", 
    "hasCustomUI", 
    "isActive", 
    "isAfterEnd", 
    "isAtBeginning", 
    "isAvailableServer", 
    "isEndSoon", 
    "isFinished", 
    "isRegistrationFinishSoon", 
    "isRegistrationFinished", 
    "isStartSoon", 
    "isStarted", 
    "removeImages", 
    "setData", 
    "setImages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__makeLeaderboards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__onImageReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, img)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__prefetchImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefetchKeyArtBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__requestImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getAvailableServers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getCardinality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDateTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getFormattedRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getIsSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardViewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getManual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getObjectiveParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPageSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadlineTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPromoBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPublishDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardingDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardsByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDateTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.hasCustomUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAfterEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAtBeginning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAvailableServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isEndSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinishSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStartSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.removeImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, images, prefetchKeyArtBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LeaderboardData(excelItems, pageNumber)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "excelItems", 
    "pageNumber"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LeaderboardData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LeaderboardData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.excelItems

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.pageNumber

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MyInfo(fullData, pageNumber, rank, battlesCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battlesCount", 
    "fullData", 
    "pageNumber", 
    "rank"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MyInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MyInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.fullData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.pageNumber

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._es

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCELED", 
    "JOINED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.formatErrorTextWithIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.formatUpdateTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recalculationTS)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.getFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, clanAbbrev, clanColor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.getStatusCountStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.getStatusTitleStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeAwardGroupDataTooltipVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardCategories, enabledAncors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeCantJoinReasonTextVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, playerData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeEventBoardsTableDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardCategories, method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeParameterTooltipVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method, amount, parameter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeTableViewHeaderVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.rank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.battlesCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.fullData (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.pageNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup - **INHERITS** -> gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.setActiveRewardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.showGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMaintenanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.participateStatusClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setEmptyDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.playerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setScrollPosS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.showNextAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.setMyPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setAwardsStripesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.pageNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.excelItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPromoBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPublishDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardsByRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getIsSquadAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__prefetchImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDateTs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinishSoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__onImageReceive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardViewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDateTs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAvailableServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtSmall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getObjectiveParameter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAtBeginning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getFormattedRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPageSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtBig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__makeLeaderboards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getCardinality (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getManual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardingDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.hasCustomUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getAvailableServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isEndSoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAfterEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadlineTs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__requestImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStartSoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.removeImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance - **INHERITS** -> gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENTBOARDS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **INHERITS** -> gui.Scaleform.daapi.view.meta.EventBoardsTableViewMeta.EventBoardsTableViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.changeLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onShowRewardCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.getEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__moveToMyPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.playerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__calculateRewardCategories (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateRewardCategoriesPlayers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onStepPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__cleanUp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getPositionByRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.showNextAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.setMyPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.leaderboardID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getMyPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.participateStatusClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updatePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.eventData (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchEventData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchLeaderboardPageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setPlayerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__scrollToRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getCategoryByRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._es - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination - **INHERITS** -> gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination.showPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination.updatePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._psr - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getExcelItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getPagesAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getPageNumber (Runtime class dictionary)