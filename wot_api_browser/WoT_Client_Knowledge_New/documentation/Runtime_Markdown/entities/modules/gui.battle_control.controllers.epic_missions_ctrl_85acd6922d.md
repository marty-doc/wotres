# gui.battle_control.controllers.epic_missions_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.epic_missions_ctrl
- **Objects:** 182
- **Updated:** 2026-12-02 11:04:04

## Objects

### gui.battle_control.controllers.epic_missions_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/epic_missions_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CONTESTED_CAPTURE_POINTS_THRESHOLD", 
    "CONTESTED_DEBOUNCE_PERIOD", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_CONSTS", 
    "EPIC_NOTIFICATION", 
    "EpicMissionsController", 
    "Event", 
    "FLBattleReservesModifier", 
    "GAME_MESSAGES_CONSTS", 
    "HQ_DAMAGE_DEBOUNCE_PERIOD", 
    "IEpicBattleMetaGameController", 
    "IViewComponentsController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MSG_ID_TO_DURATION", 
    "MSG_ID_TO_PRIORITY", 
    "MissionTriggerArgs", 
    "OVERTIME_DURATION_WARNINGS", 
    "PLAYER_RANK", 
    "PlayerMessageData", 
    "PlayerMission", 
    "R", 
    "RANK_TO_TRANSLATION", 
    "SECTOR_STATE", 
    "TIMER_WARNINGS", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "division", 
    "first", 
    "g_replayEvents", 
    "getVehicleClassFromVehicleType", 
    "i18n", 
    "makeHtmlString", 
    "namedtuple", 
    "range", 
    "typing", 
    "verify", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.CONTESTED_CAPTURE_POINTS_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.CONTESTED_DEBOUNCE_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getRankLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_NOTIFICATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BASE_ACTIVE", 
    "END_GAME", 
    "GENERAL_APPEARED", 
    "HQ_ACTIVE", 
    "HQ_BATTLE_START", 
    "HQ_DESTROYED", 
    "HQ_UNDER_ATTACK", 
    "OVERTIME", 
    "RANK_CHANGE", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "SPECIFIC_TIME", 
    "ZONE_CAPTURED", 
    "ZONE_CONTESTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "EMPTY_SUB_TITLE_TEXT", 
    "_EpicMissionsController__epicController", 
    "_EpicMissionsController__generateMissionFromData", 
    "_EpicMissionsController__invalidateMissionStatus", 
    "_EpicMissionsController__isAttacker", 
    "_EpicMissionsController__isInRetreatArea", 
    "_EpicMissionsController__isWaitingForNotification", 
    "_EpicMissionsController__makeMessageData", 
    "_EpicMissionsController__nextObjectiveMessage", 
    "_EpicMissionsController__onBeforeMissionInvalidation", 
    "_EpicMissionsController__onCrewRoleFactorAndRankUpdate", 
    "_EpicMissionsController__onDestructibleEntityHealthChanged", 
    "_EpicMissionsController__onDestructibleEntityIsActiveChanged", 
    "_EpicMissionsController__onEquipmentAdded", 
    "_EpicMissionsController__onEquipmentReset", 
    "_EpicMissionsController__onEquipmentsCleared", 
    "_EpicMissionsController__onGameNotificationRecieved", 
    "_EpicMissionsController__onOvertimeOver", 
    "_EpicMissionsController__onOvertimeStart", 
    "_EpicMissionsController__onPlayerPhysicalLaneUpdated", 
    "_EpicMissionsController__onPlayerRankUpdated", 
    "_EpicMissionsController__onPlayerSectorGroupChanged", 
    "_EpicMissionsController__onReady", 
    "_EpicMissionsController__onReplayTimeWarpFinished", 
    "_EpicMissionsController__onReplayTimeWarpStart", 
    "_EpicMissionsController__onSectorBaseActiveStateChanged", 
    "_EpicMissionsController__onSectorBasePointsUpdate", 
    "_EpicMissionsController__onSectorTransitionTimeChanged", 
    "_EpicMissionsController__onSpecificTimeReached", 
    "_EpicMissionsController__onWaypointsForPlayerActivated", 
    "_EpicMissionsController__overtimeTick", 
    "_EpicMissionsController__resetMission", 
    "_EpicMissionsController__sendIngameMessage", 
    "_EpicMissionsController__sendNotification", 
    "_EpicMissionsController__setNearestObjective", 
    "_EpicMissionsController__showBaseContestedMessage", 
    "_EpicMissionsController__updatePositions", 
    "clearViewComponents", 
    "epicMissionPanelDelayQueue", 
    "getControllerID", 
    "getCurrentMission", 
    "getNearestObjectiveData", 
    "getRankUpdateData", 
    "getUI", 
    "isVehicleAliveAndStarted", 
    "onSectorBaseCaptured", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__generateMissionFromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__invalidateMissionStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isInRetreatArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isWaitingForNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__makeMessageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__nextObjectiveMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAttacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onBeforeMissionInvalidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onCrewRoleFactorAndRankUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newFactor, allyVehID, allyNewRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objID, newHealth, maxHealth, attackerID, attackReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityIsActiveChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldIntCD, newIntCD, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onGameNotificationRecieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerPhysicalLaneUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, laneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerRankUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBaseActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBasePointsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorTransitionTimeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorId, oldTime, newTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSpecificTimeReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minutes, seconds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waypointSectorTimeTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__overtimeTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__resetMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendIngameMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__setNearestObjective

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__showBaseContestedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, baseId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.epicMissionPanelDelayQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getCurrentMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getNearestObjectiveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getRankUpdateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.isVehicleAliveAndStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.FLBattleReservesModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.GAME_MESSAGES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BASE_CAPTURED", 
    "BASE_CAPTURED_POSITIVE", 
    "BASE_CONTESTED", 
    "BASE_CONTESTED_POSITIVE", 
    "CAPTURE_BASE", 
    "DEFAULT_MESSAGE_LENGTH", 
    "DEFEAT", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "DESTROY_OBJECTIVE", 
    "DRAW", 
    "GAME_MESSAGE_PRIORITY_DEFAULT", 
    "GAME_MESSAGE_PRIORITY_END_GAME", 
    "GAME_MESSAGE_PRIORITY_HIGH", 
    "GAME_MESSAGE_PRIORITY_LOW", 
    "GENERAL_RANK_REACHED", 
    "HQ_BATTLE_STARTED", 
    "HQ_BATTLE_STARTED_POSITIVE", 
    "OBJECTIVE_DESTROYED", 
    "OBJECTIVE_DESTROYED_POSITIVE", 
    "OBJECTIVE_UNDER_ATTACK", 
    "OBJECTIVE_UNDER_ATTACK_POSITIVE", 
    "OVERTIME", 
    "RANK_UP", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "TIME_REMAINING", 
    "TIME_REMAINING_POSITIVE", 
    "UNLOCK_TANK_LEVEL", 
    "WIN", 
    "WITH_ADD_TIME", 
    "WITH_EVENT", 
    "WITH_HIDE", 
    "WITH_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.HQ_DAMAGE_DEBOUNCE_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_missions_ctrl.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.epic_missions_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MissionTriggerArgs(forceMissionUpdate, callback)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "callback", 
    "forceMissionUpdate"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MissionTriggerArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MissionTriggerArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.callback

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.forceMissionUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK.getPlayerRankByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDict"
  ], 
  "bases": [
    "gui.battle_control.controllers.game_messages_ctrl.playerMessageData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData.getDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PlayerMissionData", 
    "generateData", 
    "isBaseMission", 
    "isEmptyMission", 
    "isObjectivesMission"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.PlayerMissionData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

PlayerMissionData(objectiveType, objectiveID, missionText, subText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.generateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isBaseMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isEmptyMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isObjectivesMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.SECTOR_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.defaultdict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.epic_missions_ctrl.getVehicleClassFromVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.verify

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (expression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_control.controllers.epic_missions_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._replace (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._make (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.callback (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._asdict (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.forceMissionUpdate (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__updatePositions (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityHealthChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onWaypointsForPlayerActivated (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorTransitionTimeChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isInRetreatArea (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpStart (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getCurrentMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerPhysicalLaneUpdated (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendIngameMessage (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__setNearestObjective (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerRankUpdated (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentsCleared (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.isVehicleAliveAndStarted (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__invalidateMissionStatus (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isAttacker (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__resetMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.epicMissionPanelDelayQueue (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__nextObjectiveMessage (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerSectorGroupChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentAdded (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.onSectorBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSpecificTimeReached (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getUI (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentReset (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onBeforeMissionInvalidation (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isWaitingForNotification (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__showBaseContestedMessage (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReady (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getNearestObjectiveData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__makeMessageData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityIsActiveChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBaseActiveStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeStart (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__generateMissionFromData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBasePointsUpdate (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendNotification (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__overtimeTick (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onGameNotificationRecieved (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeOver (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getRankUpdateData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpFinished (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onCrewRoleFactorAndRankUpdate (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.FLBattleReservesModifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.GAME_MESSAGES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.defaultdict - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isObjectivesMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.PlayerMissionData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isBaseMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isEmptyMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.generateData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData - **INHERITS** -> gui.battle_control.controllers.game_messages_ctrl.playerMessageData (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData.getDict (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_NOTIFICATION - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_missions_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_missions_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_missions_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_missions_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)