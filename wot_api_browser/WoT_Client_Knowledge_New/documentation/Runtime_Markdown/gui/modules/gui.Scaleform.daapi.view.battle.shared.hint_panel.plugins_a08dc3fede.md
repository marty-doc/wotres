# gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:47

## Objects

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 112, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "ARENA_PERIOD", 
    "AccountSettings", 
    "BEFORE_START_BATTLE_PERIODS", 
    "BUSTLE_FEED_HINT_SECTION", 
    "BUSTLE_FEED_STATE", 
    "BigWorld", 
    "COMMANDER_CAM_HINT_SECTION", 
    "CROSSHAIR_VIEW_ID", 
    "CallbackDelayer", 
    "CommandMapping", 
    "CommanderCameraHintPlugin", 
    "ContainersListener", 
    "DEV_MAPS_HINT_SECTION", 
    "DeathCamHintPlugin", 
    "DevMapsHintPlugin", 
    "DynSquadHintPlugin", 
    "EVENT_BUS_SCOPE", 
    "EventsSubscriber", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "HELP_SCREEN_HINT_SECTION", 
    "HINTS_LEFT", 
    "HelpHintContext", 
    "HelpPlugin", 
    "HintData", 
    "HintPanelPlugin", 
    "HintPriority", 
    "IBC_HINT_SECTION", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "IBoostersStateProvider", 
    "ILobbyContext", 
    "IMechanicStatesListenerLogic", 
    "IRadarListener", 
    "ISettingsCore", 
    "LAST_DISPLAY_DAY", 
    "LOG_DEBUG", 
    "LoadViewEvent", 
    "MAPBOX_HINT_SECTION", 
    "MapboxHelpPlugin", 
    "MapsTrainingHelpHintPlugin", 
    "NUM_BATTLES", 
    "PHASED_MECHANIC_STATE", 
    "PILLBOX_HINT_SECTION", 
    "PRBSettings", 
    "PRE_BATTLE_HINT_SECTION", 
    "PRE_BATTLE_ROLE_HINT_SECTION", 
    "PillboxHelpPlugin", 
    "PreBattleHintPlugin", 
    "QUEST_PROGRESS_HINT_SECTION", 
    "R", 
    "RADAR_HINT_SECTION", 
    "RECHARGEABLE_NITRO_MODE_HINT_SECTION", 
    "RECHARGEABLE_NITRO_STATE", 
    "REQ_CRITERIA", 
    "RESERVES_HINT_SECTION", 
    "ROCKET_ACCELERATION_MODE_HINT_SECTION", 
    "ROCKET_ACCELERATION_STATE", 
    "ROLE_TYPE", 
    "RadarHintPlugin", 
    "RoleHelpPlugin", 
    "SHELL_PARAMS_SWITCHER_HINT_SECTION", 
    "SIEGE_HINT_SECTION", 
    "STAGED_JET_BOOSTERS_MODE_HINT_SECTION", 
    "SiegeIndicatorHintPlugin", 
    "SkillActivatedHintPlugin", 
    "TARGET_DESIGNATOR_MODE_HINT_SECTION", 
    "TARGET_DESIGNATOR_STATE", 
    "TRAJECTORY_VIEW_HINT_SECTION", 
    "TURBO_SHAFT_ENGINE_MODE_HINT_SECTION", 
    "TWIN_GUN_HINT_SECTION", 
    "TrajectoryViewHintPlugin", 
    "VEHICLE_VIEW_STATE", 
    "VIEW_ALIAS", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKeys", 
    "VehicleMechanicPlugin", 
    "VehicleMechanicStatesUpdater", 
    "ViewEventType", 
    "ViewUpdatersCollection", 
    "WHEELED_DASH_MODE_HINT_SECTION", 
    "WHEELED_MODE_HINT_SECTION", 
    "_HINT_COOLDOWN", 
    "_HINT_MIN_VEHICLE_LEVEL", 
    "_HINT_TIMEOUT", 
    "_SIEGE_STATE", 
    "_TRAJECTORY_VIEW_HINT_CHECK_STATES", 
    "_TRAJECTORY_VIEW_HINT_POSITION", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "createPlugins", 
    "dependency", 
    "eventHandler", 
    "g_eventBus", 
    "getReadableKey", 
    "getVehicleDescrMechanics", 
    "getVehicleMechanicsComponents", 
    "getVirtualKey", 
    "hasVehicleDescrMechanic", 
    "logging", 
    "makeIntCompactDescrByID", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HELP_SCREEN_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

helpScreenHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HINTS_LEFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hintsLeft

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpHintContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMMANDER_CAMERA", 
    "DEV_MAPS", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MECHANICS", 
    "ROLE_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_HINT_TIMEOUT", 
    "_HelpPlugin__callbackDelayer", 
    "_HelpPlugin__handleLoadView", 
    "_HelpPlugin__hide", 
    "_HelpPlugin__hintContext", 
    "_HelpPlugin__hintPriority", 
    "_HelpPlugin__isActive", 
    "_HelpPlugin__isInDisplayPeriod", 
    "_HelpPlugin__isShown", 
    "_HelpPlugin__isVisible", 
    "_HelpPlugin__onBattleLoading", 
    "_HelpPlugin__onHintShown", 
    "_HelpPlugin__settingKey", 
    "_HelpPlugin__settingSectionName", 
    "_HelpPlugin__settings", 
    "_HelpPlugin__showHint", 
    "_getHint", 
    "_localeRes", 
    "_sessionProvider", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HintData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HintData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.centeredMessage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.hintCtx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.isKeyLong

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetX

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetY

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.reducedPanning

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.vKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getHint", 
    "_haveHintsLeft", 
    "_shouldDelayHideTimeout", 
    "_updateBattleCounterOnUsed", 
    "_updateCounterOnBattle", 
    "_updateCounterOnStart", 
    "_updateCounterOnUsed", 
    "isSuitable", 
    "setPeriod", 
    "updateMapping"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._haveHintsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._shouldDelayHideTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (activeHint, btnID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateBattleCounterOnUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setting, dayCoolDown, battleCoolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MAPBOX_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mapboxHintSection

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._canDisplayCustomHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_PreBattleHintPlugin__battleComHintSettings", 
    "_PreBattleHintPlugin__callbackDelayer", 
    "_PreBattleHintPlugin__canDisplayBattleCommunicationHint", 
    "_PreBattleHintPlugin__canDisplayPersonalReservesActivationHint", 
    "_PreBattleHintPlugin__canDisplayQuestHint", 
    "_PreBattleHintPlugin__canDisplayVehicleHelpHint", 
    "_PreBattleHintPlugin__displayHint", 
    "_PreBattleHintPlugin__handleLoadView", 
    "_PreBattleHintPlugin__handlePressQuestBtn", 
    "_PreBattleHintPlugin__handleShowBtnHint", 
    "_PreBattleHintPlugin__hasVehicleHelpHint", 
    "_PreBattleHintPlugin__haveReqLevel", 
    "_PreBattleHintPlugin__helpHintSettings", 
    "_PreBattleHintPlugin__hintInQueue", 
    "_PreBattleHintPlugin__isActive", 
    "_PreBattleHintPlugin__isInDisplayPeriod", 
    "_PreBattleHintPlugin__onHintTimeCooldown", 
    "_PreBattleHintPlugin__onHintTimeOut", 
    "_PreBattleHintPlugin__onVehicleControlling", 
    "_PreBattleHintPlugin__questHintSettings", 
    "_PreBattleHintPlugin__reservesHintSettings", 
    "_PreBattleHintPlugin__updateHintCounterOnStart", 
    "_PreBattleHintPlugin__vehicleId", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "_makeHintData", 
    "isActive", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_MODE_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rechargeableNitroModeHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_STATES", 
    "DEPLETING", 
    "DEPLOYING", 
    "DISABLED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "PRIMED", 
    "READY", 
    "READY_STATES", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_MODE_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationModeHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_RadarHintPlugin__areOtherIndicatorsShown", 
    "_RadarHintPlugin__clearRadarCooldown", 
    "_RadarHintPlugin__hideHint", 
    "_RadarHintPlugin__onHintTimeOut", 
    "_RadarHintPlugin__onPostMortemSwitched", 
    "_RadarHintPlugin__onVehicleStateUpdated", 
    "_RadarHintPlugin__showHint", 
    "_RadarHintPlugin__updateHint", 
    "_TIME_AFTER_RADAR_COOLDOWN", 
    "_getHint", 
    "_sessionProvider", 
    "_settingsCore", 
    "isSuitable", 
    "radarActivated", 
    "radarActivationFailed", 
    "reset", 
    "setPeriod", 
    "start", 
    "startTimeOut", 
    "stop", 
    "timeOutDone", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__areOtherIndicatorsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__clearRadarCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onHintTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__updateHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivationFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.startTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.timeOutDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_BATTLES_COUNT", 
    "_HINTS_COUNT", 
    "_RoleHelpPlugin__callbackDelayer", 
    "_RoleHelpPlugin__getIsObserver", 
    "_RoleHelpPlugin__handleBattleLoading", 
    "_RoleHelpPlugin__handleLoadView", 
    "_RoleHelpPlugin__handleRoleToggleEvent", 
    "_RoleHelpPlugin__hide", 
    "_RoleHelpPlugin__initSettings", 
    "_RoleHelpPlugin__isActive", 
    "_RoleHelpPlugin__isInDisplayPeriod", 
    "_RoleHelpPlugin__isShown", 
    "_RoleHelpPlugin__isVisible", 
    "_RoleHelpPlugin__settings", 
    "_RoleHelpPlugin__showHint", 
    "_RoleHelpPlugin__vehicleCD", 
    "_getHint", 
    "_sessionProvider", 
    "isActive", 
    "isAvailableInSettings", 
    "isAvailableToShow", 
    "isSuitable", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__getIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleLoadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__initSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableInSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SHELL_PARAMS_SWITCHER_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellParamsSwitcherHintSection

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.STAGED_JET_BOOSTERS_MODE_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stagedJetBoostersModeHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TRAJECTORY_VIEW_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

trajectoryViewHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TWIN_GUN_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunHintSection

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_TrajectoryViewHintPlugin__addHint", 
    "_TrajectoryViewHintPlugin__callbackDelayer", 
    "_TrajectoryViewHintPlugin__isDeathZoneTimerDisplaying", 
    "_TrajectoryViewHintPlugin__isDestroyTimerDisplaying", 
    "_TrajectoryViewHintPlugin__isHintShown", 
    "_TrajectoryViewHintPlugin__isObserver", 
    "_TrajectoryViewHintPlugin__isSuitableVehicle", 
    "_TrajectoryViewHintPlugin__isThereAnyIndicators", 
    "_TrajectoryViewHintPlugin__onCrosshairViewChanged", 
    "_TrajectoryViewHintPlugin__onHintTimeOut", 
    "_TrajectoryViewHintPlugin__onStrategicCameraChanged", 
    "_TrajectoryViewHintPlugin__onVehicleStateUpdated", 
    "_TrajectoryViewHintPlugin__removeHint", 
    "_TrajectoryViewHintPlugin__settings", 
    "_TrajectoryViewHintPlugin__setup", 
    "_TrajectoryViewHintPlugin__wasDisplayed", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__addHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__isThereAnyIndicators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onHintTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onStrategicCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, stateValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__removeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crosshairCtrl, vehicleCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updaters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._HINT_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._logger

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.createPlugins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getVehicleDescrMechanics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getVehicleMechanicsComponents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getVirtualKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpHintContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._haveHintsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._shouldDelayHideTimeout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateBattleCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.hintCtx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.isKeyLong (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.vKey (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetX (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetY (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.priority (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.centeredMessage (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.reducedPanning (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageRight (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__isThereAnyIndicators (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__removeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onStrategicCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__addHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **INHERITS** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__clearRadarCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.startTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivationFailed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.timeOutDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableToShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableInSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__initSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._makeHintData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__canShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicCommand - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.startTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarActivationFailed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.timeOutDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__handleDeathFreeCamState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__getTargetDesignatorCmp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onTryTargetDesignatorActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onHintUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__getSuitableSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__addHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onToggleVoipChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__removeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onDynSquadCreatedOrJoined (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__canShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PRBSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__displayHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._getHintDataByCMD (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__onHintShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)