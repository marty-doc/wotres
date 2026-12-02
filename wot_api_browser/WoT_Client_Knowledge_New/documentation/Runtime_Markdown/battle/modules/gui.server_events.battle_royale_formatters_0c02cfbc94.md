# gui.server_events.battle_royale_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.server_events.battle_royale_formatters
- **Objects:** 51
- **Updated:** 2026-12-02 11:16:04

## Objects

### gui.server_events.battle_royale_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/battle_royale_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_ROYALE", 
    "BRSections", 
    "ILobbyContext", 
    "IngameBattleRoyaleResultsViewDataFormatter", 
    "SOLO_ITEMS_ORDER", 
    "SQUAD_ITEMS_ORDER", 
    "StatsItemType", 
    "_ETYPE", 
    "_logger", 
    "dependency", 
    "logging", 
    "vos_collections"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ARENA_BONUS_TYPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.BATTLE_ROYALE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 312, 
  "attribute_names": [
    "ALERTMESSAGE_CEASEFIREALLSERVERS", 
    "ALERTMESSAGE_CEASEFIRECURRENTSERVER", 
    "ALERTMESSAGE_CHANGESERVERBUTTON", 
    "ALERTMESSAGE_MODEISFINISHED", 
    "ALERTMESSAGE_MODEISUNAVAILABLE", 
    "BANNER_INFO_DISABLED", 
    "BANNER_INFO_SEASONACTIVE", 
    "BANNER_SEASONDATE_SEASONLASTS", 
    "BANNER_SUBTITLE", 
    "BANNER_TIMELEFT_HOUR", 
    "BANNER_TIMELEFT_HOURS", 
    "BANNER_TIMELEFT_MINUTES", 
    "BANNER_TIMER_LESSONEMIN", 
    "BANNER_TITLE", 
    "BATTLERESULT_BATTLEPASSWIDGET_CHAPTERNOTCHOSEN", 
    "BATTLERESULT_BATTLEPASSWIDGET_PROGRESSIONCOMPLETED", 
    "BATTLERESULT_BATTLEPASSWIDGET_SUBMIT", 
    "BATTLERESULT_BATTLEPASSWIDGET_TITLE", 
    "BATTLERESULT_BATTLEPASSWIDGET_TOOLTIPS_CHAPTERNOTCHOSEN", 
    "BATTLERESULT_BATTLEPASSWIDGET_TOOLTIPS_INPROGRESS", 
    "BATTLERESULT_BATTLEPASSWIDGET_TOOLTIPS_PROGRESSIONCOMPLETED", 
    "BATTLERESULT_BATTLEQUESTSWIDGET_QUESTSCOMPLETE", 
    "BATTLERESULT_BATTLEQUESTSWIDGET_TITLE", 
    "BATTLERESULT_BATTLEREWARD_TITLE", 
    "BATTLERESULT_BUTTON_HANGAR", 
    "BATTLERESULT_INBATTLE_REWARDWARNING", 
    "BATTLERESULT_INBATTLE_SKIPANIM_ESC", 
    "BATTLERESULT_INBATTLE_SKIPANIM_TEXT", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_BUTTON_TEXT", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_CLAN", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_HEADER_PLATOON", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_HEADER_RANDOMPLATOON", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_HEADER_SOLO", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_TEXT_SOLO", 
    "BATTLERESULT_PREMIUMREWARDS_TITLE", 
    "BATTLERESULT_PREMIUMREWARDS_TOOLTIP", 
    "BATTLERESULT_PROGRESSSTAGE", 
    "BATTLERESULT_STATS_ANONYMIZER_BODY", 
    "BATTLERESULT_STATS_ANONYMIZER_ENEMY_HEADER", 
    "BATTLERESULT_STATS_ANONYMIZER_HEADER", 
    "BATTLERESULT_STATS_BODY_DAMAGEBLOCKEDBYARMOR", 
    "BATTLERESULT_STATS_BODY_DAMAGEDEALT", 
    "BATTLERESULT_STATS_BODY_KILLS", 
    "BATTLERESULT_STATS_BODY_PLACE", 
    "BATTLERESULT_STATS_BODY_SQUADKILLS", 
    "BATTLERESULT_STATS_HEADER_DAMAGEBLOCKEDBYARMOR", 
    "BATTLERESULT_STATS_HEADER_DAMAGEDEALT", 
    "BATTLERESULT_STATS_HEADER_KILLS", 
    "BATTLERESULT_STATS_HEADER_PLACE", 
    "BATTLERESULT_STATS_HEADER_SQUADKILLS", 
    "BATTLERESULT_STATS_TITLE_DAMAGEBLOCKEDBYARMOR", 
    "BATTLERESULT_STATS_TITLE_DAMAGEDEALT", 
    "BATTLERESULT_STATS_TITLE_KILLS", 
    "BATTLERESULT_STATS_TITLE_PLACE", 
    "BATTLERESULT_STATS_TITLE_SQUADKILLS", 
    "BATTLERESULT_TAB_LEADERBOARD", 
    "BATTLERESULT_TAB_RESULT", 
    "BATTLERESULT_TITLE_SQUADDESTROYED", 
    "BATTLERESULT_TITLE_VEHICLEDESTROYED", 
    "BATTLERESULT_TITLE_VICTORYFIRST", 
    "BATTLERESULT_TITLE_VICTORYOTHER", 
    "BATTLEROYALECAROUSEL_LOCKEDTOOLTIP_BODY", 
    "BATTLEROYALECAROUSEL_LOCKEDTOOLTIP_HEADER", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNACTIVATEDSQUAD_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNACTIVATED_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNACTIVATED_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNED_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNED_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNNOTAVAILABLESOON_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNNOTAVAILABLE_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNNOTAVAILABLE_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RETURNTOBATTLE_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_INBATTLE_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_INBATTLE_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_PICKUP_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_PICKUP_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_RESPAWNING_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_SQUADMANRESPAWNED_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_SQUADMANRESPAWNED_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_STAYINCOVER_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_STAYINCOVER_TITLE", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_BONUSACTIVATED", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_BONUSFORFIRSTPLACE", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_COLECTED", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_TITLE", 
    "BUTTON_MODULES", 
    "BUTTON_REPAIR", 
    "CEASEFIRE_HEADER_CEASEFIREALLSERVERS", 
    "CEASEFIRE_HEADER_CEASEFIRECURRENTSERVER", 
    "CEASEFIRE_HEADER_MODEISUNAVAILABLE", 
    "CEASEFIRE_HEADER_SCHEDULE", 
    "CEASEFIRE_TEMPLATE_SCHEDULE", 
    "CEASEFIRE_TEXT_CEASEFIREALLSERVERS", 
    "CEASEFIRE_TEXT_CEASEFIRECURRENTSERVER", 
    "CEASEFIRE_TEXT_MODEISUNAVAILABLE", 
    "COMMANDERINFO_COMMONRANK", 
    "COMMANDERINFO_DESCRIPTION_CHINA", 
    "COMMANDERINFO_DESCRIPTION_FRANCE", 
    "COMMANDERINFO_DESCRIPTION_GERMANY", 
    "COMMANDERINFO_DESCRIPTION_POLAND", 
    "COMMANDERINFO_DESCRIPTION_SWEDEN", 
    "COMMANDERINFO_DESCRIPTION_UK", 
    "COMMANDERINFO_DESCRIPTION_USA", 
    "COMMANDERINFO_DESCRIPTION_USSR", 
    "COMMANDERINFO_FULLNAME_CHINA", 
    "COMMANDERINFO_FULLNAME_FRANCE", 
    "COMMANDERINFO_FULLNAME_GERMANY", 
    "COMMANDERINFO_FULLNAME_POLAND", 
    "COMMANDERINFO_FULLNAME_SWEDEN", 
    "COMMANDERINFO_FULLNAME_UK", 
    "COMMANDERINFO_FULLNAME_USA", 
    "COMMANDERINFO_FULLNAME_USSR", 
    "COMMANDERTOOLTIP_SPECIALTY_SKILLS", 
    "COMMANDERTOOLTIP_VEHICLEDESCRIPTION", 
    "FRAGPANEL_SQUADSCOUNT", 
    "HANGARRESULTS_BTNS_SCORE", 
    "HANGARRESULTS_BTNS_SUMMARY", 
    "HANGARVEHICLEINFO_CLOSEBTN", 
    "HANGARVEHICLEINFO_MODULETREETIP", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_NOTE", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_NOTEHIGHLIGHT1", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_NOTEHIGHLIGHT2", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TITLE", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TITLEDESCR", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TUTORIAL", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TUTORIALHIGHLIGHT", 
    "HANGARVEHICLEINFO_TUTORIALTEXT", 
    "LEVELUP_SEVERALTITLES", 
    "LEVELUP_TITLE", 
    "LEVELUP_TWOTITLES", 
    "LEVEL_UP_MAX_LEVEL_INFO_DESCRIPTION", 
    "LEVEL_UP_MAX_LEVEL_INFO_TITLE", 
    "MODESELECTOR_CYCLEISCOMING", 
    "MODESELECTOR_CYCLENOTSTARTED", 
    "PLAYERSPANEL_TITLE", 
    "PLAYERSTATS_DAMAGEBLOCKEDBYARMORSTAT_NAME", 
    "PLAYERSTATS_DAMAGEDEALTSTAT_NAME", 
    "PLAYERSTATS_KILLSSTAT_NAME", 
    "PLAYERSTATS_KILLSSTAT_SQUAD_NAME", 
    "PLAYERSTATS_PLACESTAT_NAME", 
    "PLAYERSTATS_TITLE", 
    "PLAYER_ERRORS_RADARINCOOLDOWN", 
    "PLAYER_ERRORS_VEHICLEISNOTDAMAGED", 
    "PLAYER_MESSAGES_CH00_CLINGEBOT_SH_DESTROYED", 
    "PLAYER_MESSAGES_DEATH_BY_BOT_ENEMY_ALLY", 
    "PLAYER_MESSAGES_DEATH_BY_BOT_ENEMY_ENEMY", 
    "PLAYER_MESSAGES_G00_BOMBER_SH_DESTROYED", 
    "PLAYER_MESSAGES_MINEFIELD_DESTROYED", 
    "PLAYER_MESSAGES_MINEFIELD_INSTALLED", 
    "PLAYER_MESSAGES_MODULETYPE_HULL", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLECHASSIS", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLEENGINE", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLEGUN", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLERADIO", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLETURRET", 
    "PLAYER_MESSAGES_RADAR_IS_READY_TO_USE", 
    "PLAYER_MESSAGES_VEHICLE_LEVEL_MAXED", 
    "PLAYER_MESSAGES_VEHICLE_LEVEL_UP", 
    "PLAYER_MESSAGES_VEHICLE_UPGRADE", 
    "POSTMORTEMPANEL_FIRSTTIP_BODY", 
    "POSTMORTEMPANEL_FIRSTTIP_TITLE", 
    "POSTMORTEMPANEL_SECONDTIP_BODY", 
    "POSTMORTEMPANEL_SECONDTIP_TITLE", 
    "PREBATTLE_BUTTONTITLE", 
    "PREBATTLE_DROPDOWNTITLE", 
    "PREBATTLE_LISTTITLE", 
    "PREBATTLE_MAPARZAGIR", 
    "PREBATTLE_MAPDREAMLAND", 
    "PREBATTLE_MAPRANDOM", 
    "PREBATTLE_TEAMFOOTERTITLE", 
    "PREBATTLE_TITLE", 
    "PREBATTLE_USERFOOTERTITLE", 
    "PREBATTLE_USERNOTREADY", 
    "PREBATTLE_USERREADY", 
    "PRIMETIME_STATUS_CYCLEFINISHEDONTHISSERVER", 
    "PRIMETIME_TOOLTIP_ENDOFCYCLEONTHISSERVER", 
    "PROXYPANEL_BUTTON", 
    "PROXYPANEL_LABEL", 
    "PROXYPANEL_STORE", 
    "QUESTSTOOLTIP_TIMELEFT", 
    "RADAR_HINT_NOBINDING", 
    "RADAR_HINT_PRESS", 
    "RADAR_HINT_TEXT", 
    "SEASON_202206_NAME", 
    "SELECTRESPAWN_BTNDESCRIPTION", 
    "SELECTRESPAWN_BUTTON_LAND", 
    "SELECTRESPAWN_DESCRIPTION", 
    "SELECTRESPAWN_HEADER", 
    "SELECTRESPAWN_TEXT_SELECTRESPAWN", 
    "SELECTRESPAWN_TEXT_STARTHERE", 
    "SELECTRESPAWN_TITLE_SELECTRESPAWN", 
    "STATUSNOTIFICATIONTIMERS_BERSERK_ACTIVE", 
    "STATUSNOTIFICATIONTIMERS_DAMAGINGCORRODINGSHOT", 
    "STATUSNOTIFICATIONTIMERS_DEATHZONE", 
    "STATUSNOTIFICATIONTIMERS_DEATHZONEWARNING", 
    "STATUSNOTIFICATIONTIMERS_FIRECIRCLE", 
    "STATUSNOTIFICATIONTIMERS_HALFOVERTURNED", 
    "STATUSNOTIFICATIONTIMERS_HEALPOINT_HEALED", 
    "STATUSNOTIFICATIONTIMERS_HEALPOINT_HEALING", 
    "STATUSNOTIFICATIONTIMERS_HPRESTOREONDAMAGE", 
    "STATUSNOTIFICATIONTIMERS_INSPIRE_INSPIRED", 
    "STATUSNOTIFICATIONTIMERS_LOOT_ADVANCED", 
    "STATUSNOTIFICATIONTIMERS_LOOT_AIRDROP", 
    "STATUSNOTIFICATIONTIMERS_LOOT_BASIC", 
    "STATUSNOTIFICATIONTIMERS_LOOT_CORPSE", 
    "STATUSNOTIFICATIONTIMERS_LOOT_MULTIPLE", 
    "STATUSNOTIFICATIONTIMERS_LOOT_PICKUP", 
    "STATUSNOTIFICATIONTIMERS_REPAIRPOINT", 
    "STATUSNOTIFICATIONTIMERS_SHOTPASSION", 
    "STATUSNOTIFICATIONTIMERS_SMOKE_ALLY", 
    "STATUSNOTIFICATIONTIMERS_SMOKE_DAMAGING", 
    "STATUSNOTIFICATIONTIMERS_THUNDERSTRIKE", 
    "STATUS_TIMELEFT", 
    "STATUS_TIMELEFT_DAYS", 
    "STATUS_TIMELEFT_HOURS", 
    "STATUS_TIMELEFT_LESSMIN", 
    "STATUS_TIMELEFT_MIN", 
    "TECHPARAMS_TYPE_DAMAGE", 
    "TECHPARAMS_TYPE_DIFFICULTY", 
    "TECHPARAMS_TYPE_MOBILITY", 
    "TECHPARAMS_TYPE_SPOTTING", 
    "TECHPARAMS_TYPE_SURVIVABILITY", 
    "TECHTREE_BODY_ARMOR", 
    "TECHTREE_BODY_HEALTH", 
    "TECHTREE_BODY_MOBILITY", 
    "TECHTREE_ENGINE_ACCELERATION", 
    "TECHTREE_ENGINE_SPEED", 
    "TECHTREE_GUN_ALPHA", 
    "TECHTREE_GUN_AUTO_LOADER", 
    "TECHTREE_GUN_CLIP", 
    "TECHTREE_GUN_DPM", 
    "TECHTREE_GUN_DUALGUN", 
    "TECHTREE_GUN_HE", 
    "TECHTREE_GUN_MACHINEGUN", 
    "TECHTREE_GUN_PIERCING", 
    "TECHTREE_RADAR_COOLDOWN", 
    "TECHTREE_RADAR_DISTANCE", 
    "TECHTREE_TURRET_ARMOR", 
    "TECHTREE_TURRET_HEALTH", 
    "TECHTREE_TURRET_ROTATION_SPEED", 
    "TOOLTIPS_AWARDS_ACHIEVEMENT", 
    "TOOLTIPS_AWARDS_BADGE", 
    "TOOLTIPS_AWARDS_PATTERN", 
    "TOOLTIPS_RESPAWN_COMMON_DESCRIPTION", 
    "TOOLTIPS_RESPAWN_FOOTER_TEXT", 
    "TOOLTIPS_RESPAWN_PLATOON_DESCRIPTION", 
    "TOOLTIPS_RESPAWN_PLATOON_TITLE", 
    "TOOLTIPS_RESPAWN_SOLO_DESCRIPTION", 
    "TOOLTIPS_RESPAWN_SOLO_TITLE", 
    "TOOLTIPS_RESPAWN_SUBTITLE", 
    "TOOLTIPS_RESPAWN_TITLE", 
    "TOOLTIPS_VEHICLE_DESCRIPTION", 
    "TOOLTIP_BATTLETYPESELECTOR_BONUS", 
    "TOOLTIP_BATTLETYPESELECTOR_BONUSDESCRIPTION_CREDITS", 
    "TOOLTIP_BATTLETYPESELECTOR_BONUSDESCRIPTION_EXPERIENCE", 
    "TOOLTIP_BATTLETYPESELECTOR_BONUSTITLE", 
    "TOOLTIP_BATTLETYPESELECTOR_DESCRIPTION_PLATOON", 
    "TOOLTIP_BATTLETYPESELECTOR_DESCRIPTION_SOLO", 
    "TOOLTIP_BATTLETYPESELECTOR_DESCRIPTION_TEAM", 
    "TOOLTIP_BATTLETYPESELECTOR_HEADER_PLATOON", 
    "TOOLTIP_BATTLETYPESELECTOR_HEADER_SOLO", 
    "TOOLTIP_BATTLETYPESELECTOR_HEADER_TEAM", 
    "TOOLTIP_PROGRESSION_LEADERBOARDREWARD_BATTLETYPESHEADER_29", 
    "TOOLTIP_PROGRESSION_LEADERBOARDREWARD_BATTLETYPESHEADER_30", 
    "TOOLTIP_PROGRESSION_LEADERBOARDREWARD_HEADER", 
    "TOOLTIP_PROGRESSION_LEADERBOARDREWARD_TEXT_PLACE", 
    "TOOLTIP_PROGRESSION_LEADERBOARDREWARD_TEXT_PLACES", 
    "TOURNAMENT_DESCRIPTION", 
    "TOURNAMENT_FIGHTBUTTON_NOTREADY", 
    "TOURNAMENT_FIGHTBUTTON_READY", 
    "TOURNAMENT_NOTIFICATION_COMMONERRORMESSAGE", 
    "TOURNAMENT_NOTIFICATION_NO_PLACES", 
    "TOURNAMENT_TITLE", 
    "TOURNAMENT_TYPE_SOLO", 
    "TOURNAMENT_TYPE_SQUAD", 
    "UPGRADEPANEL_ALERT_0", 
    "UPGRADEPANEL_ALERT_1", 
    "UPGRADEPANEL_ALERT_2", 
    "UPGRADEPANEL_ALERT_3", 
    "UPGRADEPANEL_ALERT_4", 
    "UPGRADEPANEL_DESCRIPTION", 
    "UPGRADEPANEL_TITLE_DEFAULT", 
    "UPGRADEPANEL_TITLE_HULL", 
    "UPGRADEPANEL_TITLE_VEHICLECHASSIS", 
    "UPGRADEPANEL_TITLE_VEHICLEENGINE", 
    "UPGRADEPANEL_TITLE_VEHICLEGUN", 
    "UPGRADEPANEL_TITLE_VEHICLERADIO", 
    "UPGRADEPANEL_TITLE_VEHICLETURRET", 
    "VEHICLEFEATURES_SPEC_ARMOR", 
    "VEHICLEFEATURES_SPEC_DAMAGE", 
    "VEHICLEFEATURES_SPEC_DPM", 
    "VEHICLEFEATURES_SPEC_HP", 
    "VEHICLEFEATURES_SPEC_PENETRATION", 
    "VEHICLEFEATURES_SPEC_RADAR", 
    "VEHICLEFEATURES_SPEC_REVOLVER", 
    "VEHICLEFEATURES_SPEC_SPEED", 
    "VEHICLEFEATURES_SUBTITLE_DESCRIPTION", 
    "VEHICLEFEATURES_SUBTITLE_FORCE", 
    "VEHICLEFEATURES_SUBTITLE_WEAK", 
    "VEHMODULECONFIGURATOR_DELIMITER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.BRSections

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_IngameBattleRoyaleResultsViewDataFormatter__createStatItem", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getBlockedDamage", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getDamageDealt", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getKilled", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getPlace", 
    "_IngameBattleRoyaleResultsViewDataFormatter__lobbyContext", 
    "_IngameBattleRoyaleResultsViewDataFormatter__maxPlaceValue", 
    "getSummaryStats", 
    "isInSquad", 
    "playersCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__createStatItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value, descr, imgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getBlockedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__maxPlaceValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.getSummaryStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.isInSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.playersCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.server_events.battle_royale_formatters.StatsItemType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DAMAGE_BLOCK", 
    "DAMAGE_DEAL", 
    "KILLS_SOLO", 
    "KILLS_SQUAD", 
    "PLACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters._ETYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.battle_royale_formatters._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.battle_royale_formatters - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.server_events.battle_royale_formatters.BATTLE_ROYALE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters._ETYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.battle_royale_formatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.battle_royale_formatters - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getKilled (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getBlockedDamage (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.getSummaryStats (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getPlace (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_PROPERTY** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.playersCount (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__createStatItem (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_PROPERTY** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.isInSquad (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__maxPlaceValue (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getDamageDealt (Runtime class dictionary)
- gui.server_events.battle_royale_formatters - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.server_events.battle_royale_formatters.BRSections - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.battle_royale_formatters.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.battle_royale_formatters.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.battle_royale_formatters.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.StatsItemType - **INHERITS** -> __builtin__.object (Runtime class __bases__)