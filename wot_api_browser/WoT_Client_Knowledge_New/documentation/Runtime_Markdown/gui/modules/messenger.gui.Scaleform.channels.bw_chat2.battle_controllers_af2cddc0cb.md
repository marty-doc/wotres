# messenger.gui.Scaleform.channels.bw_chat2.battle_controllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw_chat2.battle_controllers
- **Objects:** 103
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BattleLayout", 
    "BigWorld", 
    "CLIENT_ERROR_ID", 
    "ClientError", 
    "CommonChannelController", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_KEYS", 
    "EVENT_BUS_SCOPE", 
    "EpicTeamChannelController", 
    "IBattleSessionProvider", 
    "ID_TO_BASENAME", 
    "LOG_ERROR", 
    "MESSENGER_COMMAND_TYPE", 
    "MESSENGER_LIMITS", 
    "MessengerEvent", 
    "PROTO_TYPE", 
    "SoftException", 
    "SquadChannelController", 
    "TeamChannelController", 
    "_ChannelController", 
    "_EPIC_MINIMAP_ZOOM_MODE_SCALE", 
    "_NONCAPTURED_BASES_FOR_LANE_DICT", 
    "_check_arena_in_waiting", 
    "absolute_import", 
    "chat_message", 
    "dependency", 
    "functools", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getBroadcastIsInCoolDownMessage", 
    "i18n", 
    "isBattleChatEnabled", 
    "isCurrentPlayer", 
    "proto_getter"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "_formatMessage", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "getChannel", 
    "getHistory", 
    "getSettings", 
    "isEnabled", 
    "removeView", 
    "sendMessage", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CLIENT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_broadcast", 
    "isEnabled"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE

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

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getRankLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EVENT_BUS_SCOPE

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

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EpicTeamChannelController__getNameSuffix", 
    "_formatCommand", 
    "_formatMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._EpicTeamChannelController__getNameSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider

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

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Damage and Destruction, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Damage and Destruction, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Visual Effects, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Ballistics and Shells, Battle Logic, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MESSENGER_COMMAND_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MESSENGER_LIMITS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MessengerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SoftException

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

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_broadcast", 
    "canSendMessage", 
    "isEnabled", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "filterMessage", 
    "isEnabled", 
    "sendCommand"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.filterMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_formatCommand", 
    "_formatMessage", 
    "activate", 
    "canSendMessage", 
    "clear", 
    "filterMessage", 
    "getSettings", 
    "proto", 
    "sessionProvider"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.BattleLayout"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.filterMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._EPIC_MINIMAP_ZOOM_MODE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._check_arena_in_waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.getBroadcastIsInCoolDownMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (coolDown)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.isBattleChatEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (common=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.isCurrentPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers - **IMPORTS** -> functools (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.filterMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **INHERITS** -> messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._EpicTeamChannelController__getNameSuffix (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._check_arena_in_waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError - **INHERITS** -> messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorName (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.createError (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.layout.BattleLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.filterMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers - **IMPORTS** -> messenger.formatters.chat_message (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MessengerEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter.get (Runtime class dictionary)