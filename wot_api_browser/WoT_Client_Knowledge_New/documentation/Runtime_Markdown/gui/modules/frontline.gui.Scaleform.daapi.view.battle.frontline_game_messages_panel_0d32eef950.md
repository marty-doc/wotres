# frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel
- **Objects:** 76
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_game_messages_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleHintComponent", 
    "BattleHintQueueParams", 
    "BattleReplay", 
    "EPIC_BATTLE", 
    "FrontlineMessagePanel", 
    "GAME_MESSAGES_CONSTS", 
    "GameMessagesPanelMeta", 
    "IBattleSessionProvider", 
    "PlayerMessageData", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "makeEpicBattleFinishResultLabel", 
    "randomReservesEvents", 
    "typing"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent._cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.getBattleHintsQueueParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.onFadeOutFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_hintClass", 
    "_maxSize", 
    "_name", 
    "_queueClass", 
    "_queueId", 
    "_withFadeOut", 
    "createHint", 
    "createQueue", 
    "queueId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams.createHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams.createQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams.queueId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE.getRankLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontlineMessagePanel__onIngameMessageReady", 
    "_dispose", 
    "_hideHint", 
    "_populate", 
    "_showHint", 
    "onMessageEnded", 
    "onMessageHiding", 
    "onMessagePhaseStarted", 
    "onMessageStarted", 
    "sendEndGameMessage", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
    "gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._FrontlineMessagePanel__onIngameMessageReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessageEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessageHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessagePhaseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, modificator, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessageStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, modificator, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.sendEndGameMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winningTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GAME_MESSAGES_CONSTS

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_addMessageS", 
    "as_clearMessagesS", 
    "onMessageEnded", 
    "onMessageHiding", 
    "onMessagePhaseStarted", 
    "onMessageStarted"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.as_addMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.as_clearMessagesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessageEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessageHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessagePhaseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, modificator, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessageStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, modificator, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.PlayerMessageData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDict"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.PlayerMessageData.getDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.PlayerMessageData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.makeEpicBattleFinishResultLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.randomReservesEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **INHERITS** -> gui.battle_control.controllers.battle_hints.component.BattleHintComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._showHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessageHiding (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessageEnded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.sendEndGameMessage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessageStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._hideHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel.onMessagePhaseStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.FrontlineMessagePanel._FrontlineMessagePanel__onIngameMessageReady (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GAME_MESSAGES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel - **EXPOSES_RUNTIME_INSTANCE** -> ReservesEvents.ReservesEvents (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.as_clearMessagesS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.as_addMessageS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessageHiding (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessagePhaseStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessageEnded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.GameMessagesPanelMeta.onMessageStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams.queueId (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams.createQueue (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintQueueParams.createHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **INHERITS** -> gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent._showHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent._hideHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.hideHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.showHint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.PlayerMessageData - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.PlayerMessageData - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_game_messages_panel.PlayerMessageData.getDict (Runtime class dictionary)