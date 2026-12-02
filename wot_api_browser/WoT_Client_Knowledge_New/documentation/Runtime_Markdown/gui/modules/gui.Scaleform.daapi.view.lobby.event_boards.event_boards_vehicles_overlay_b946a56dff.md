# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay
- **Objects:** 81
- **Updated:** 2026-12-02 11:01:20

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vehicles_overlay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "EVENT_BOARDS", 
    "EVENT_TYPE", 
    "EventBoardsVehiclesOverlay", 
    "EventBoardsVehiclesOverlayMeta", 
    "IItemsCache", 
    "LEVELS_RANGE", 
    "REQ_CRITERIA", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "int2roman", 
    "makeFiltersVO", 
    "makeVehicleVO", 
    "packNationsFilter", 
    "packVehicleLevelsFilter", 
    "packVehicleTypesFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_sumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_sumseqn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_param_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.table_stripe_all_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.task_eventtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.task_objective_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.time_day

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.time_period

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.tooltip_top_amount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.tooltip_top_description_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLASS", 
    "LEVEL", 
    "NATION", 
    "ROLE", 
    "TEAMS", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventBoardsVehiclesOverlay__filters", 
    "_EventBoardsVehiclesOverlay__lid", 
    "_EventBoardsVehiclesOverlay__opener", 
    "_setData", 
    "applyFilters", 
    "changeFilter", 
    "itemsCache", 
    "setOpener"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventBoardsVehiclesOverlayMeta.EventBoardsVehiclesOverlayMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay._setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay.applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, level, isMain, compatibleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay.setOpener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "applyFilters", 
    "as_setFiltersS", 
    "as_setHeaderS", 
    "as_setVehiclesS", 
    "changeFilter"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.as_setFiltersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.as_setHeaderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.as_setVehiclesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.makeFiltersVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.makeVehicleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.packNationsFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nations=(u'germany', u'ussr', u'usa', u'france', u'uk', u'china', u'japan', u'czech', u')

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.packVehicleLevelsFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (levelRange=(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11))

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.packVehicleTypesFilter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.as_setVehiclesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.as_setHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlayMeta.as_setFiltersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay - **INHERITS** -> gui.Scaleform.daapi.view.meta.EventBoardsVehiclesOverlayMeta.EventBoardsVehiclesOverlayMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay._setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.EventBoardsVehiclesOverlay.setOpener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)