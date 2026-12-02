# gui.Scaleform.daapi.view.battle.classic.team_bases_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.team_bases_panel
- **Objects:** 78
- **Updated:** 2026-12-02 11:00:42

## Objects

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "I18N_INGAME_GUI", 
    "IBattleSessionProvider", 
    "TeamBasesPanel", 
    "TeamBasesPanelMeta", 
    "_MAX_INVADERS_COUNT", 
    "_SETTINGS_TO_CONTROL_POINT", 
    "_SETTINGS_TO_TEAM", 
    "_TeamBaseSettingItem", 
    "_getSettingItem", 
    "absolute_import", 
    "dependency", 
    "getBattleSubTypeBaseNumber", 
    "i18n", 
    "isControlPointExists", 
    "team_bases_ctrl", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_TeamBasesPanel__getInvadersCountStr", 
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TeamBasesPanelMeta.TeamBasesPanelMeta", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel._TeamBasesPanel__getInvadersCountStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturedTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, _, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.blockTeamBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setOffsetForEnemyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.stopTeamBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_addS", 
    "as_clearS", 
    "as_removeS", 
    "as_setCapturedS", 
    "as_setOffsetForEnemyPointsS", 
    "as_stopCaptureS", 
    "as_updateCaptureDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_addS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, barId, sortWeight, colorType, title, points, captureTime, vehiclesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_clearS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_removeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setCapturedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setOffsetForEnemyPointsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_stopCaptureS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_updateCaptureDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, points, rate, captureTime, vehiclesCount, captureString, colorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._MAX_INVADERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_arenaTypeID", 
    "_baseID", 
    "_blocked", 
    "_captured", 
    "_capturing", 
    "_color", 
    "_subTypeBaseID", 
    "_team", 
    "_weight", 
    "captured", 
    "getBattleSubTypeBaseNumber", 
    "getBlockedString", 
    "getCapturedString", 
    "getCapturingString", 
    "getColor", 
    "getWeight", 
    "setup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBattleSubTypeBaseNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBlockedString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturedString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturingString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, baseID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._getSettingItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientID, ownTeam, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.getBattleSubTypeBaseNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID, team, baseID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.isControlPointExists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_clearS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setCapturedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_removeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_addS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_stopCaptureS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_updateCaptureDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setOffsetForEnemyPointsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturedString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturingString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBattleSubTypeBaseNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getWeight (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBlockedString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel - **IMPORTS** -> gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.TeamBasesPanelMeta.TeamBasesPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setTeamBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.stopTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturedTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.blockTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel._TeamBasesPanel__getInvadersCountStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)