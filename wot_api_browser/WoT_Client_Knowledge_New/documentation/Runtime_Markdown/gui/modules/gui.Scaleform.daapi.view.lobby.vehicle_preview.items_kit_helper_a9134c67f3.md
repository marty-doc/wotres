# gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:32

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/items_kit_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 119, 
  "attribute_names": [
    "BOX_TYPE", 
    "BoosterGUIItemProxy", 
    "COMMON", 
    "CONST_CONTAINER", 
    "Container", 
    "CrewTypes", 
    "Currency", 
    "CustomizationType", 
    "EPIC_BATTLE", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "ItemSortRule", 
    "MAX_OPTIONAL_DEVICES_SLOTS", 
    "MONEY_ZERO_GOLD", 
    "Money", 
    "NUM_SHELLS_SLOTS", 
    "OFFER_CHANGED_EVENT", 
    "QUESTS", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RES_SHOP", 
    "SLOT_HIGHLIGHT_TYPES", 
    "StyleInstallInfo", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_PREVIEW", 
    "_ANY_ITEM_TYPE", 
    "_BOOSTER_ITEM_TYPE", 
    "_BOX_ITEM", 
    "_BuiltinEquipmentNodeContainer", 
    "_CLOSE_QUOTES", 
    "_CUSTOMIZATION_ITEM_TYPE", 
    "_CUSTOMIZATION_TYPES_MAP", 
    "_CustomCrewSkillsNodeContainer", 
    "_DOUBLE_CLOSE_QUOTES", 
    "_DOUBLE_OPEN_QUOTES", 
    "_EXCLUDE_ITEMS", 
    "_EquipmentNodeContainer", 
    "_FRONTLINE_GIFTS", 
    "_FrontlineNodeContainer", 
    "_GiftNodeContainer", 
    "_ICONS", 
    "_NATIVE_ITEM_TYPE", 
    "_NOT_FOUND_ICONS", 
    "_NodeContainer", 
    "_OPEN_QUOTES", 
    "_OptDeviceNodeContainer", 
    "_PACK_ITEMS_SORT_ORDER", 
    "_PREM_ICONS", 
    "_PriorityNodeContainer", 
    "_ShellNodeContainer", 
    "_TOOLTIP_TYPE", 
    "_UNCOUNTABLE_ITEM_TYPE", 
    "_UNLIMITED_ITEMS_COUNT", 
    "_checkItemType", 
    "_createItemVO", 
    "_getBoxTooltipVO", 
    "_getItemKey", 
    "_getSuitableShellsForVehicle", 
    "_ms", 
    "_packDataMultiVehicles", 
    "_packDataOneVehicle", 
    "_sortItemsByOrder", 
    "absolute_import", 
    "addBuiltInEquipment", 
    "addCompensationInfo", 
    "backport", 
    "canInstallStyle", 
    "collapseItemsPack", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getActiveOffer", 
    "getCDFromId", 
    "getCompensateItemsCount", 
    "getCouponBonusesForItemPack", 
    "getCouponDiscountForItemPack", 
    "getDataMultiVehicles", 
    "getDataOneVehicle", 
    "getItemDescription", 
    "getItemIcon", 
    "getItemTitle", 
    "getItemTooltipType", 
    "getTooltipText", 
    "icons", 
    "itertools", 
    "lookupItem", 
    "makeCD", 
    "makeTooltip", 
    "maxsize", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "namedtuple", 
    "showAwardsTooltip", 
    "showItemTooltip", 
    "text_styles", 
    "typing", 
    "vehicle_adjusters", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.COMMON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "CLANTAG", 
    "CLOSE", 
    "COMMON_BULLET", 
    "COMMON_CLOSE_QUOTES", 
    "COMMON_COLON", 
    "COMMON_DASH", 
    "COMMON_DASHES", 
    "COMMON_DOT", 
    "COMMON_NBSP", 
    "COMMON_OPEN_QUOTES", 
    "COMMON_PERCENT", 
    "COMMON_SEMI_DASH", 
    "COMMON_SLASH", 
    "DROPDOWN_PLACEHOLDER_SELECT", 
    "DURATION_DAYS", 
    "DURATION_HOURS", 
    "DURATION_MINUTES", 
    "DURATION_SECONDS", 
    "DURATION_UNLIMITED", 
    "INPUT_PLACEHOLDER_EMAIL", 
    "INPUT_PLACEHOLDER_PASSWORD", 
    "INPUT_PLACEHOLDER_SEARCH", 
    "MULTIPLIER", 
    "MULTIPLIERSMALL", 
    "NUMBERABBREV", 
    "PERCENTVALUE", 
    "PLUS", 
    "PLUSPERCENTVALUE", 
    "PLUSVALUE", 
    "PLUSVALUEWITHSPACE", 
    "PROGRESS", 
    "RELATIVEDATETIME_HOUR_PAST", 
    "RELATIVEDATETIME_MINUTES_PAST", 
    "RELATIVEDATETIME_NOW", 
    "RELATIVEDATETIME_TODAY", 
    "RELATIVEDATETIME_YESTERDAY", 
    "TIMER_DAYS", 
    "TIMER_HOURS", 
    "TIMER_MINUTES", 
    "UIKIT_SELECT_PLACEHOLDER", 
    "VALUEPLUS", 
    "XVALUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Container

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CrewTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 342, 
  "attribute_names": [
    "ABILITYINFO_MANAGE_ABILITIES", 
    "ABILITYINFO_MANAGE_ABILITIES_DESC", 
    "ABILITYINFO_PARAMS_AIRSTRIKE_BOMBSNUMBER", 
    "ABILITYINFO_PARAMS_AIRSTRIKE_DROPAREA", 
    "ABILITYINFO_PARAMS_AIRSTRIKE_STUN", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_ACTIVATIONDELAY", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_BOMBSNUMBER", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_LIFETIME", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_SHELL", 
    "ABILITYINFO_PARAMS_ARTILLERY_AREARADIUS", 
    "ABILITYINFO_PARAMS_ARTILLERY_DURATION", 
    "ABILITYINFO_PARAMS_ARTILLERY_SHOTSNUMBER", 
    "ABILITYINFO_PARAMS_COMMON_COOLDOWNTIME", 
    "ABILITYINFO_PARAMS_COMMON_DELAY", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_HEALTHREGENPERTICK", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_HEALTIME", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_INITIALHEAL", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_MINESDAMAGEREDUCEFACTOR", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_MINESDAMAGEREDUCEFACTOR_VALUE", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_RESUPPLYHEALTHPOINTSFACTOR", 
    "ABILITYINFO_PARAMS_INSPIRE_CREWROLESFACTOR", 
    "ABILITYINFO_PARAMS_INSPIRE_DURATION", 
    "ABILITYINFO_PARAMS_INSPIRE_INACTIVATIONDELAY", 
    "ABILITYINFO_PARAMS_INSPIRE_RADIUS", 
    "ABILITYINFO_PARAMS_INSPIRE_SELFINCREASEFACTORS", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_CAPTUREBLOCKBONUSTIME", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_CAPTURESPEEDFACTOR", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_RESUPPLYCOOLDOWNFACTOR", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_RESUPPLYSHELLSFACTOR", 
    "ABILITYINFO_PARAMS_RECON_DELAY", 
    "ABILITYINFO_PARAMS_RECON_REVEALEDAREA", 
    "ABILITYINFO_PARAMS_RECON_REVEALEDAREA_VALUE", 
    "ABILITYINFO_PARAMS_RECON_SPOTTINGDURATION", 
    "ABILITYINFO_PARAMS_SMOKE_CREWROLESFACTOR", 
    "ABILITYINFO_PARAMS_SMOKE_PROJECTILESNUMBER", 
    "ABILITYINFO_PARAMS_SMOKE_TARGETEDAREA", 
    "ABILITYINFO_PARAMS_SMOKE_TOTALDURATION", 
    "ABILITYINFO_PARAMS_SMOKE_VISIONRADIUSFACTOR", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_DEMASKFOLIAGEFACTOR", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_DEMASKMOVINGFACTOR", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_DURATION", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_INVISIBILITYADDITIVETERM", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_PASSIVECIRCULARVISIONRADIUS", 
    "ABILITYINFO_PROPERTIES_DYNAMIC", 
    "ABILITYINFO_PROPERTIES_STATIC", 
    "ABILITYINFO_UNITS_METER", 
    "ABILITYINFO_UNITS_SECONDS", 
    "ADVANCE_MESSAGE_TXT", 
    "ADVANCE_MISSION_TXT", 
    "AMMUNITIONSETUP_BTN_INFO_HINT", 
    "AWARDS_ACCEPTBUTTON", 
    "AWARDS_MULTIPLIER", 
    "AWARDS_SUBTITLE1", 
    "AWARDS_SUBTITLE2", 
    "AWARDS_TITLE", 
    "BASE_CONTESTED_ATK", 
    "BASE_CONTESTED_DEF", 
    "BATTLERESULTS_ARMOR", 
    "BATTLERESULTS_ASSISTANCE", 
    "BATTLERESULTS_CRITS", 
    "BATTLERESULTS_DAMAGE", 
    "BATTLERESULTS_KILL", 
    "BATTLERESULTS_SPOTTING", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "COMMAND_SHORTCUT_TITLE", 
    "DEPLOYMENTMAP_LANEPLAYERLIMITREACHED", 
    "DEPLOYMENTMAP_RESPAWNWARNING", 
    "DEPLOYMENTMAP_SPGLIMITREACHED", 
    "DIALOGS_QUOTEDNAME", 
    "DIALOGS_TITLE_BUY_ITEM", 
    "DIALOGS_TITLE_BUY_ITEMS", 
    "DIALOGS_TITLE_INSTALL_ITEM", 
    "DIALOGS_TITLE_INSTALL_ITEMS", 
    "EPICBATTLEITEM_SUPPLYPOINTS", 
    "EPICBATTLEITEM_SUPPLYPOINTS_BODY", 
    "EPICBATTLEITEM_SUPPLYPOINTS_DESCRIPTION", 
    "EPICBATTLEITEM_SUPPLYPOINTS_HEADER", 
    "EPICBATTLESCAROUSEL_LOBBY_LEVELINFO", 
    "EPICBATTLESCAROUSEL_LOBBY_LEVELINFO_LEVEL", 
    "EPICBATTLESCAROUSEL_LOCKEDTOOLTIP_BODY", 
    "EPICBATTLESCAROUSEL_LOCKEDTOOLTIP_HEADER", 
    "EPICTRAINING_INFO_OTHERLABEL", 
    "EPICTRAINING_INFO_TEAM1LANELABEL", 
    "EPICTRAINING_INFO_TEAM2LANELABEL", 
    "EPIC_BATTLE_META_VIEW_ABILITIES", 
    "EPIC_BATTLE_META_VIEW_ACQUIRE_SKILL", 
    "EPIC_BATTLE_META_VIEW_COMMANDER_LEVEL", 
    "EPIC_BATTLE_META_VIEW_MAX_SKILL", 
    "GAME_ALL_ENEMIES_DEFEATED", 
    "GAME_ALL_HQS_DESTROYED", 
    "GAME_ALL_TANKS_DEFEATED", 
    "GAME_DEFEAT", 
    "GAME_DRAW", 
    "GAME_TIME_OVER", 
    "GAME_VICTORY", 
    "GLOBAL_MSG_ATK_FOCUS_HQ_SHORT", 
    "GLOBAL_MSG_ATK_TIME_SHORT", 
    "GLOBAL_MSG_DEF_FOCUS_HQ_SHORT", 
    "GLOBAL_MSG_DEF_TIME_SHORT", 
    "GLOBAL_MSG_LANE_CENTER_SHORT", 
    "GLOBAL_MSG_LANE_EAST_SHORT", 
    "GLOBAL_MSG_LANE_WEST_SHORT", 
    "GLOBAL_MSG_SAVE_TANKS_SHORT", 
    "HELP_WINDOW_COMMUNICATION", 
    "HELP_WINDOW_COMMUNICATION_DESCRIPTION", 
    "HELP_WINDOW_OVERVIEW_MAP", 
    "HELP_WINDOW_OVERVIEW_MAP_DESCRIPTION", 
    "HELP_WINDOW_RECOVERY", 
    "HELP_WINDOW_RECOVERY_DESCRIPTION", 
    "HELP_WINDOW_RESERVES", 
    "HELP_WINDOW_RESERVES_DESCRIPTION", 
    "HQ_UNDER_ATTACK_ATK", 
    "HQ_UNDER_ATTACK_DEF", 
    "IN_GAME_RANK_EXPERIENCE_TEXT", 
    "LANE_CENTRAL_NAME", 
    "LANE_EAST_NAME", 
    "LANE_WEST_NAME", 
    "METAABILITYSCREEN_ABILITY_LEVEL", 
    "METAABILITYSCREEN_ABILITY_LOCKED", 
    "METAABILITYSCREEN_ABILITY_MAX_LEVEL", 
    "METAABILITYSCREEN_ABILITY_NOT_POINTS", 
    "METAABILITYSCREEN_ABILITY_NOT_UNLOCKED", 
    "METAABILITYSCREEN_ACTIVATION_DEPENDS", 
    "METAABILITYSCREEN_HOW_TO_ACTIVATE", 
    "MISSIONS_PRIMARY_ATK_BASE", 
    "MISSIONS_PRIMARY_ATK_HQ", 
    "MISSIONS_PRIMARY_ATK_HQ_ADDITIONAL_INFO", 
    "MISSIONS_PRIMARY_ATK_HQ_SUB_TITLE", 
    "MISSIONS_PRIMARY_ATK_LONGDESCRIPTION", 
    "MISSIONS_PRIMARY_DEF_BASE", 
    "MISSIONS_PRIMARY_DEF_HQ", 
    "MISSIONS_PRIMARY_DEF_HQ_ADDITIONAL_INFO", 
    "MISSIONS_PRIMARY_DEF_HQ_SUB_TITLE", 
    "MISSIONS_PRIMARY_DEF_LONGDESCRIPTION", 
    "MISSIONS_UNLOCKTANKLEVEL", 
    "MISSION_PRIMARY_TITLE", 
    "MISSION_TITLE", 
    "MISSION_ZONE_CLOSING_ATK", 
    "MISSION_ZONE_CLOSING_DEF", 
    "OVERTIME_LABEL", 
    "PLAYER_ERRORS_EQUIPMENT_ISWORKING", 
    "PLAYER_ERRORS_MINEFIELDISINTERSECTED", 
    "PRIMETIME_APPLYBTN", 
    "PRIMETIME_CANCELBTN", 
    "PRIMETIME_CONTINUEBTN", 
    "PRIMETIME_ENDOFCYCLE", 
    "PRIMETIME_MANYSERVERSAVAILABLE", 
    "PRIMETIME_ONESERVERAVAILABLE", 
    "PRIMETIME_PRIMEISAVAILABLE", 
    "PRIMETIME_PRIMEWILLBEAVAILABLE", 
    "PRIMETIME_SERVERS", 
    "PRIMETIME_SERVERTOOLTIP", 
    "PRIMETIME_SERVERUNAVAILABLETOOLTIP", 
    "PRIMETIME_STATUS_CYCLEFINISHEDONTHISSERVER", 
    "PRIMETIME_STATUS_DISABLE", 
    "PRIMETIME_STATUS_DISABLEDONTHISSERVER", 
    "PRIMETIME_STATUS_NOPRIMETIMEONTHISSERVER", 
    "PRIMETIME_STATUS_NOPRIMETIMESONALLSERVERS", 
    "PRIMETIME_STATUS_THISENABLE", 
    "PRIMETIME_STEELHUNTER_TITLE", 
    "PRIMETIME_TITLE", 
    "PRIMETIME_TITLEWELCOME", 
    "PROGRESS_TIMERS_ACTIVE", 
    "PROGRESS_TIMERS_FULLY_EQUIPPED", 
    "PROGRESS_TIMERS_RESUPPLY", 
    "PROGRESS_TIMERS_UNAVAILABLE", 
    "QUESTSTOOLTIP_EPICBATTLE_HEADER", 
    "QUESTSTOOLTIP_EPICBATTLE_LESSTHANDAY", 
    "QUESTSTOOLTIP_EPICBATTLE_RESTRICT_LEVEL", 
    "QUESTSTOOLTIP_EPICBATTLE_STARTIN", 
    "QUESTSTOOLTIP_EPICBATTLE_STEELHUNTER_HEADER", 
    "QUESTSTOOLTIP_EPICBATTLE_TIMELEFT", 
    "QUESTSTOOLTIP_EPICBATTLE_UNAVAILABLE", 
    "RANK_ALLRESERVEUPGRADED", 
    "RANK_CREWROLESFACTORPROMOTION", 
    "RANK_CREWROLESFACTORPROMOTION1", 
    "RANK_CREWROLESFACTORSELF", 
    "RANK_NO_NAME", 
    "RANK_PROMOTION", 
    "RANK_RANK1", 
    "RANK_RANK2", 
    "RANK_RANK3", 
    "RANK_RANK4", 
    "RANK_RANK5", 
    "RANK_RANK6", 
    "RANK_RANK_ENUM", 
    "RANK_RECERVEUNLOCKED", 
    "RANK_RESERVEUPGRADED", 
    "RANK_SLOTUNLOCKED", 
    "RANK_SLOT_2", 
    "RANK_SLOT_3", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_DISABLED", 
    "RECOVERY_PANEL_BASE_TEXT", 
    "RECOVERY_PANEL_RECOVERY_CANCEL", 
    "RECOVERY_PANEL_RECOVERY_CANCELLED", 
    "RECOVERY_PANEL_RECOVERY_REQUESTED", 
    "REINFORCEMENTSPANEL_INTEXT", 
    "REINFORCEMENT_CAPTURE_NEXT_BASE_TEXT", 
    "REINFORCEMENT_REINFORCEMENT_IN_TEXT", 
    "REINFORCEMENT_UNAVAILABLE", 
    "RESERVE_LEVEL_1", 
    "RESERVE_LEVEL_2", 
    "RESERVE_LEVEL_3", 
    "RESERVE_LEVEL_4", 
    "RESPAWNSCREEN_DEPLOYMENTLANE1", 
    "RESPAWNSCREEN_DEPLOYMENTLANE2", 
    "RESPAWNSCREEN_DEPLOYMENTLANE3", 
    "RESPAWNSCREEN_HEADERTITLE", 
    "RESPAWNSCREEN_RESPAWNWARNING", 
    "RESPAWNSCREEN_SECONDSTIMERTEXT", 
    "RESPAWN_AUTO_TIMER_TXT", 
    "RESPAWN_DEPLOY_BUTTON", 
    "RESPAWN_GOLD_AMMO_NOT_AVAILABLE", 
    "RESPAWN_SHOP_TITLE", 
    "RESPAWN_TANKS_LEFT", 
    "RETREAT_MESSAGE_TXT", 
    "RETREAT_MISSION_TXT", 
    "REWARDSELECTION_SUBTITLE", 
    "REWARDSELECTION_TITLE", 
    "SCOREPANEL_STAGE1", 
    "SCOREPANEL_STAGE2", 
    "SCOREPANEL_STAGE3", 
    "SEASON_201902_NAME", 
    "SEASON_202002_NAME", 
    "SEASON_202108_NAME", 
    "SEASON_ALL_NAME_ENUM", 
    "SELECTORTOOLTIP_EPICBATTLE_ATTENTION_ASSUREDLOWPERFORMANCE_DESCRIPTION", 
    "SELECTORTOOLTIP_EPICBATTLE_ATTENTION_ASSUREDLOWPERFORMANCE_TITLE", 
    "SELECTORTOOLTIP_EPICBATTLE_ATTENTION_INFORMATIVELOWPERFORMANCE_DESCRIPTION", 
    "SELECTORTOOLTIP_EPICBATTLE_ATTENTION_INFORMATIVELOWPERFORMANCE_TITLE", 
    "SELECTORTOOLTIP_EPICBATTLE_ATTENTION_POSSIBLELOWPERFORMANCE_DESCRIPTION", 
    "SELECTORTOOLTIP_EPICBATTLE_ATTENTION_POSSIBLELOWPERFORMANCE_TITLE", 
    "SELECTORTOOLTIP_EPICBATTLE_BODY", 
    "SELECTORTOOLTIP_EPICBATTLE_BODYVEHICLELEVEL", 
    "SELECTORTOOLTIP_EPICBATTLE_ENDED_BODY", 
    "SELECTORTOOLTIP_EPICBATTLE_FROZEN", 
    "SELECTORTOOLTIP_EPICBATTLE_HEADER", 
    "SELECTORTOOLTIP_EPICBATTLE_STARTIN", 
    "SELECTORTOOLTIP_EPICBATTLE_TIMELEFT", 
    "SELECTORTOOLTIP_EPICBATTLE_TIMETABLE_DASH", 
    "SELECTORTOOLTIP_EPICBATTLE_TIMETABLE_TITLE", 
    "SELECTORTOOLTIP_EPICBATTLE_TIMETABLE_TODAY", 
    "SELECTORTOOLTIP_EPICBATTLE_TIMETABLE_TOMORROW", 
    "SKILL_CATEGORY_FIRESUPPORT", 
    "SKILL_CATEGORY_RECONNAISSANCE", 
    "SKILL_CATEGORY_TACTICS", 
    "SPECTATOR_MODE_CAMERA_CONTROLS_TITLE", 
    "SPECTATOR_MODE_CAMERA_MOUSE_ROTATE", 
    "SPECTATOR_MODE_CAMERA_WASD", 
    "SPECTATOR_MODE_FOLLOW_TEXT", 
    "SPECTATOR_MODE_FOLLOW_TITLE", 
    "SPECTATOR_MODE_MSG_TEXT", 
    "SPECTATOR_MODE_MSG_TITLE", 
    "SPECTATOR_MODE_UNFOLLOW_TEXT", 
    "SPECTATOR_MODE_UNFOLLOW_TITLE", 
    "STATUSNOTIFICATIONTIMERS_CAPTUREBLOCK_BLOCKED", 
    "STATUSNOTIFICATIONTIMERS_DEATHZONE", 
    "STATUSNOTIFICATIONTIMERS_HEALPOINT_HEALED", 
    "STATUSNOTIFICATIONTIMERS_HEALPOINT_HEALING", 
    "STATUSNOTIFICATIONTIMERS_INSPIRE_INSPIRED", 
    "STATUSNOTIFICATIONTIMERS_INSPIRE_INSPIRING", 
    "STATUSNOTIFICATIONTIMERS_REPAIRPOINT", 
    "STATUSNOTIFICATIONTIMERS_SMOKE_ALLY", 
    "STATUSNOTIFICATIONTIMERS_SMOKE_ENEMY", 
    "STATUSNOTIFICATIONTIMERS_SMOKE_ENEMYPOSTEFFECT", 
    "STATUSNOTIFICATIONTIMERS_STEALTHRADAR_ACTIVE", 
    "STATUSNOTIFICATIONTIMERS_STEALTHRADAR_INACTIVE", 
    "STATUS_TIMELEFT", 
    "STATUS_TIMELEFT_DAYS", 
    "STATUS_TIMELEFT_HOURS", 
    "STATUS_TIMELEFT_LESSMIN", 
    "STATUS_TIMELEFT_MIN", 
    "SUPER_PLATOON_PANEL_TITLE", 
    "TAB_SCREEN_GENERALBONUSDESCR", 
    "TAB_SCREEN_GENERALBONUSVALUE", 
    "TAB_SCREEN_SHOW_ALL_LANES", 
    "TAB_SCREEN_SHOW_MY_LANE", 
    "TEAM1NAME", 
    "TEAM2NAME", 
    "TOOLTIPS_CHOOSEREWARDS_DESC", 
    "TOOLTIPS_COMMON_DISABLED", 
    "TOOLTIPS_COMMON_TITLE", 
    "TOOLTIPS_END", 
    "TOOLTIPS_SLOTSETUPINFO_OPEN_DESC", 
    "TOOLTIPS_SLOTSETUPINFO_OPEN_TITLE", 
    "TOOLTIPS_SLOTSETUPINFO_RESERVE_LOCKED", 
    "TOOLTIPS_SLOTSETUPINFO_RESERVE_PURCHASED", 
    "TOOLTIPS_SLOTSETUPINFO_SCHEME", 
    "TOOLTIPS_SLOTSETUPINFO_SUBTITLE", 
    "TOOLTIPS_SLOTSETUPINFO_TITLE_AT_SPG", 
    "TOOLTIPS_SLOTSETUPINFO_TITLE_HEAVYTANK", 
    "TOOLTIPS_SLOTSETUPINFO_TITLE_LIGHTTANK", 
    "TOOLTIPS_SLOTSETUPINFO_TITLE_MEDIUMTANK", 
    "TOOLTIPS_SLOTSETUPINFO_TITLE_SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE.getRankLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemSortRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FRONTLINE", 
    "REGULAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.MAX_OPTIONAL_DEVICES_SLOTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.NUM_SHELLS_SLOTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.OFFER_CHANGED_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offerChanged

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4028, 
  "attribute_names": [
    "MAPS_SHOP_ARTEFACTS_180X135_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_180X135_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTERREPLACE_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTER_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BUILTINEQUIPMENT_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_180X135_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_180X135_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_180X135_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_180X135_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_1_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_2_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_3_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTPLUS_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYBASIC_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYUPGRADED_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_180X135_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_180X135_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_180X135_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_180X135_MENTORING_LICENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_180X135_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_180X135_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_180X135_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_360X270_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_360X270_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_360X270_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_360X270_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_360X270_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_360X270_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_360X270_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_360X270_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_360X270_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_360X270_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_360X270_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_360X270_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_360X270_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_600X450_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_600X450_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_600X450_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_600X450_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_600X450_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_600X450_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_600X450_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_600X450_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_600X450_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_600X450_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_600X450_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_600X450_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_600X450_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_ALL_ENUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_ALL_ENUM", 
    "MAPS_SHOP_CURRENCY_180X135_BON", 
    "MAPS_SHOP_CURRENCY_180X135_CREDITS", 
    "MAPS_SHOP_CURRENCY_180X135_FREEXP", 
    "MAPS_SHOP_CURRENCY_180X135_GOLD", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_CAMO", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_STYLE", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_ALL_ENUM", 
    "MAPS_SHOP_KPI_BONS_BENEFITS", 
    "MAPS_SHOP_KPI_CROW_BENEFITS", 
    "MAPS_SHOP_KPI_FREEXP_RESERVE", 
    "MAPS_SHOP_KPI_INFINITY_BENEFITS", 
    "MAPS_SHOP_KPI_MONEY_BENEFITS", 
    "MAPS_SHOP_KPI_STAR_ICON_BENEFITS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_180X135_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_180X135_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_360X270_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_360X270_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_600X450_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_600X450_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_ALL_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_CHINA", 
    "MAPS_SHOP_NATIONS_FLAG_CZECH", 
    "MAPS_SHOP_NATIONS_FLAG_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_FRANCE", 
    "MAPS_SHOP_NATIONS_FLAG_GERMANY", 
    "MAPS_SHOP_NATIONS_FLAG_ITALY", 
    "MAPS_SHOP_NATIONS_FLAG_JAPAN", 
    "MAPS_SHOP_NATIONS_FLAG_POLAND", 
    "MAPS_SHOP_NATIONS_FLAG_SWEDEN", 
    "MAPS_SHOP_NATIONS_FLAG_UK", 
    "MAPS_SHOP_NATIONS_FLAG_USA", 
    "MAPS_SHOP_NATIONS_FLAG_USSR", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_1", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_14", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_180", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_2", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_3", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_30", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_360", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_7", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_90", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_WOT", 
    "MAPS_SHOP_REWARDS_48X48_ADDITIONALBRIEFING", 
    "MAPS_SHOP_REWARDS_48X48_COMBATPAYMENTS", 
    "MAPS_SHOP_REWARDS_48X48_CREW", 
    "MAPS_SHOP_REWARDS_48X48_EFFECT_ICON", 
    "MAPS_SHOP_REWARDS_48X48_EQUIPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_EXP", 
    "MAPS_SHOP_REWARDS_48X48_FREEEXP", 
    "MAPS_SHOP_REWARDS_48X48_FRONTLINE_COUPON", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_14DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_180DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_1DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_2DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_30DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_360DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_3DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_7DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_90DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANK", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANKRENT", 
    "MAPS_SHOP_REWARDS_48X48_MILITARYEXERCISES", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BONDS", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_EVENT_COIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_GOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getArtefactIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getBoosterIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getModuleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.hasShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.hasStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.hasVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StyleInstallInfo(canInstall, style, vehicle)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canInstall", 
    "style", 
    "vehicle"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StyleInstallInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StyleInstallInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo.canInstall

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo.style

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW.getBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW.getOfferLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._BOX_ITEM

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CREW_COUNT", 
    "_install", 
    "getVO", 
    "parseCrewSkills"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
  ]
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer._install

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer.parseCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._EquipmentNodeContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_install"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._EquipmentNodeContainer._install

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._EquipmentNodeContainer"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addItem", 
    "wrapVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer.wrapVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_addItemToNextNode", 
    "_install", 
    "_sortChildren", 
    "addItem", 
    "destroy", 
    "getNextNode", 
    "getVO", 
    "goodiesCache", 
    "itemsCache", 
    "wrapVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer._addItemToNextNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer._install

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer._sortChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.getNextNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.wrapVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._OptDeviceNodeContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_install"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._OptDeviceNodeContainer._install

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._OptDeviceNodeContainer"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_install", 
    "_sortChildren"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer._install

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer._sortChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._UNLIMITED_ITEMS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._checkItemType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._createItemVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._getItemKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._getSuitableShellsForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._packDataOneVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root, itemsPack, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.addBuiltInEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packItems, itemsCache, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.addCompensationInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.canInstallStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getActiveOffer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getCDFromId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemType, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getCompensateItemsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getCouponBonusesForItemPack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getCouponDiscountForItemPack

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getDataMultiVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getDataOneVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getItemDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getItemIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getItemTitle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.getItemTooltipType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.lookupItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, itemsCache, goodiesCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.makeCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.mayObtainForMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.mayObtainWithMoneyExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CrewTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo.canInstall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.StyleInstallInfo.vehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getBoosterIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.hasVehicleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getModuleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.hasStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getArtefactIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.hasShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.RES_SHOP.getStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer._install (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._ShellNodeContainer._sortChildren (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.COMMON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer.addItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._FrontlineNodeContainer.wrapVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer._install (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer.parseCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._CustomCrewSkillsNodeContainer.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._EquipmentNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._EquipmentNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._EquipmentNodeContainer._install (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer._install (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer._addItemToNextNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.addItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.wrapVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.getNextNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer._sortChildren (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._OptDeviceNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._OptDeviceNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._OptDeviceNodeContainer._install (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemSortRule - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Container - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.description (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.extra (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.title (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.compensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackEntry.groupID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._PriorityNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._PriorityNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._PriorityNodeContainer.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._PriorityNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._PriorityNodeContainer.addItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer.wrapVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer.addItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._GiftNodeContainer._sortChildren (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._BuiltinEquipmentNodeContainer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._NodeContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._BuiltinEquipmentNodeContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper._BuiltinEquipmentNodeContainer._install (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.intCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.mayInstall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.getHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.BoosterGUIItemProxy.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.items_kit_helper - **IMPORTS** -> gui.shared.gui_items.vehicle_adjusters (Runtime module namespace reference)