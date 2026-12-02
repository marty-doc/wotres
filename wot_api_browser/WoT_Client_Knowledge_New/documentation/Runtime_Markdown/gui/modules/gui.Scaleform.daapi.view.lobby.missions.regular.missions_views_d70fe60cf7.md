# gui.Scaleform.daapi.view.lobby.missions.regular.missions_views

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.regular.missions_views
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:40

## Objects

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_views.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "BUTTON_LINKAGES", 
    "BigWorld", 
    "CurrentVehicleMissionsView", 
    "CurrentVehicleMissionsViewMeta", 
    "DialogsInterface", 
    "EVENTBOARDS_ALIASES", 
    "EVENT_BOARDS", 
    "EVENT_BUS_SCOPE", 
    "EventBoardsMaintenance", 
    "IBrowserController", 
    "IEventsCache", 
    "ILobbyContext", 
    "IMarathonEventsController", 
    "IReloginController", 
    "LOG_ERROR", 
    "LoadViewEvent", 
    "MissionsCategoriesView", 
    "MissionsEventBoardsView", 
    "MissionsEventBoardsViewMeta", 
    "MissionsGroupedView", 
    "MissionsGroupedViewMeta", 
    "MissionsMarathonView", 
    "MissionsMarathonViewMeta", 
    "PremiumConfigs", 
    "QUESTS", 
    "QUESTS_ALIASES", 
    "R", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "STORE_CONSTANTS", 
    "VIEW_ALIAS", 
    "Waiting", 
    "_GroupedMissionsView", 
    "_ms", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "backport", 
    "caches", 
    "checkEventExist", 
    "dependency", 
    "events", 
    "expandGroup", 
    "g_eventBus", 
    "hideMissionDetails", 
    "icons", 
    "isDailyQuest", 
    "isGroupMinimized", 
    "isMarathon", 
    "isPremium", 
    "makeHtmlString", 
    "partial", 
    "settings", 
    "showHangar", 
    "showMissionsCategories", 
    "showTankPremiumAboutPage", 
    "text_styles", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.BUTTON_LINKAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CurrentVehicleMissionsView__onBlocksDataChanged", 
    "_dispose", 
    "_getBackground", 
    "setBuilder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CurrentVehicleMissionsViewMeta.CurrentVehicleMissionsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView._CurrentVehicleMissionsView__onBlocksDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView.setBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, builder, filterData, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENTBOARDS_ALIASES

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_sumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_sumseqn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_param_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.table_stripe_all_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.task_eventtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.task_objective_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.time_day

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.time_period

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.tooltip_top_amount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.tooltip_top_description_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EventBoardsMaintenance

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EventBoardsMaintenance.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EventBoardsMaintenance"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MissionsCategoriesView__onServerSettingsChange", 
    "_MissionsCategoriesView__showDQInMissionsTab", 
    "_dispose", 
    "_getBackground", 
    "_getViewQuestFilter", 
    "_lobbyContext", 
    "_populate", 
    "getViewQuestFilter", 
    "getViewQuestFilterIncludingDailyQuests", 
    "onClickButtonDetails", 
    "setShowDQInMissionsTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._MissionsCategoriesView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._getViewQuestFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.getViewQuestFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.getViewQuestFilterIncludingDailyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.onClickButtonDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.setShowDQInMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_MissionsEventBoardsView__onFilterApply", 
    "_MissionsEventBoardsView__onViewLoaded", 
    "_MissionsEventBoardsView__openDetailsContainer", 
    "_MissionsEventBoardsView__tableViewDisposed", 
    "_dispose", 
    "_getBackground", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_setMaintenance", 
    "awardClick", 
    "expand", 
    "onRefresh", 
    "orderClick", 
    "participateClick", 
    "registrationClick", 
    "serverClick", 
    "techniqueClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsEventBoardsViewMeta.MissionsEventBoardsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__onFilterApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__openDetailsContainer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__tableViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._setMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.awardClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.orderClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.participateClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.registrationClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.serverClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.techniqueClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_setMaintenanceS", 
    "as_setPlayFadeInTweenEnabledS", 
    "awardClick", 
    "expand", 
    "openBoardView", 
    "orderClick", 
    "participateClick", 
    "registrationClick", 
    "serverClick", 
    "techniqueClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.as_setMaintenanceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, message1, message2, buttonLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.as_setPlayFadeInTweenEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.awardClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.openBoardView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.orderClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.participateClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.registrationClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.serverClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.techniqueClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBackground", 
    "_getDummy", 
    "_getViewQuestFilter", 
    "dummyClicked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView._getDummy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView._getViewQuestFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView.dummyClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "clickActionBtn", 
    "expand", 
    "onClickButtonDetails"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta.clickActionBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta.onClickButtonDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_MissionsMarathonView__cancelLoadBrowserCallback", 
    "_MissionsMarathonView__loadBrowser", 
    "_MissionsMarathonView__updateBrowserProperties", 
    "_MissionsMarathonView__updateEvents", 
    "_browserCtrl", 
    "_dispose", 
    "_marathonsCtrl", 
    "_onEventsUpdate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "closeView", 
    "eventsCache", 
    "getSuitableEvents", 
    "markVisited", 
    "reload", 
    "setActive", 
    "setBuilder", 
    "setMarathon", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsMarathonViewMeta.MissionsMarathonViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__cancelLoadBrowserCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__updateBrowserProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__updateEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._onEventsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.getSuitableEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.setBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, builder, filterData, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.setMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_loadBrowserS", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta.as_loadBrowserS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.PremiumConfigs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "clickActionBtn", 
    "expand"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView.clickActionBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.checkEventExist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.expandGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, isExpanded)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.hideMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.isDailyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.isGroupMinimized

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.isMarathon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.isPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.partial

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.showMissionsCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=, groupID=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.showTankPremiumAboutPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias=overlayBrowserView)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.as_setMaintenanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.participateClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.techniqueClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.as_setPlayFadeInTweenEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.awardClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.openBoardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.registrationClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.serverClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.orderClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsViewMeta.expand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonViewMeta.as_loadBrowserS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.BUTTON_LINKAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IBrowserController.delBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsEventBoardsViewMeta.MissionsEventBoardsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.serverClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.participateClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__tableViewDisposed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__onFilterApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.orderClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__openDetailsContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.onRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._setMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.techniqueClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView._MissionsEventBoardsView__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.awardClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.expand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsEventBoardsView.registrationClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.CurrentVehicleMissionsViewMeta.CurrentVehicleMissionsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView._CurrentVehicleMissionsView__onBlocksDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView.setBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsView._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsMarathonViewMeta.MissionsMarathonViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.setBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__updateBrowserProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__updateEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._MissionsMarathonView__cancelLoadBrowserCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.reload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.setMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView._onEventsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsMarathonView.getSuitableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView.clickActionBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView.expand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EventBoardsMaintenance - **INHERITS** -> gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EventBoardsMaintenance - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EventBoardsMaintenance.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENTBOARDS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController.doRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IReloginController.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.shared.actions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.setShowDQInMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._getViewQuestFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._MissionsCategoriesView__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.getViewQuestFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.getViewQuestFilterIncludingDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsCategoriesView.onClickButtonDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views._GroupedMissionsView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView._getViewQuestFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView._getDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedView._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.CurrentVehicleMissionsViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta.clickActionBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta.onClickButtonDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.MissionsGroupedViewMeta.expand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views - **IMPORTS** -> gui.server_events.caches (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_views.IMarathonEventsController.getQuestsData (Runtime class dictionary)