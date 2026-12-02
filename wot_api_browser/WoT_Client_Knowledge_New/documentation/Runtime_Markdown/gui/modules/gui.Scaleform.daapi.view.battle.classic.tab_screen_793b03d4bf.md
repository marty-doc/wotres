# gui.Scaleform.daapi.view.battle.classic.tab_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.tab_screen
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:42

## Objects

### gui.Scaleform.daapi.view.battle.classic.tab_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/tab_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AccountSettings", 
    "BattleReplay", 
    "BattleTeamStatsViewLogger", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "IEventsCache", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "ISettingsCore", 
    "PERSONAL_MISSIONS", 
    "QUESTSPROGRESS", 
    "QUESTS_PROGRESS", 
    "QuestsProgressViewType", 
    "R", 
    "RES_ICONS", 
    "SELECTED_QUEST_IN_REPLAY", 
    "TabScreenComponent", 
    "TabScreenMeta", 
    "TabsAliases", 
    "_TabsBuilder", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_replayEvents", 
    "icons", 
    "logging", 
    "makeString", 
    "text_styles", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.BattleTeamStatsViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.BattleTeamStatsViewLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.BattleTeamStatsViewLogger"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE", 
    "QUESTAWARDSCREEN_CONTINUEBTN_LABEL", 
    "QUESTAWARDSCREEN_NEXTQUESTBTN_LABEL", 
    "QUESTAWARDSCREEN_NEXTQUEST_TITLE_QUESTACCEPT", 
    "QUESTAWARDSCREEN_NEXTQUEST_TITLE_QUESTIMPROVE", 
    "QUESTAWARDSCREEN_OKBTN_LABEL", 
    "QUESTAWARDSCREEN_OPERATION", 
    "QUESTAWARDSCREEN_QUEST", 
    "QUESTAWARDSCREEN_RECRUITBTN_LABEL", 
    "QUESTPROGRESSTRACKING_STATUS_ONPAUSE", 
    "QUESTPROGRESSTRACKING_TRACKINGSTATUS", 
    "QUESTSTATUS_TANKCONDITION", 
    "SIDEBAR_COMPLETED", 
    "SIDEBAR_FULLCOMPLETED", 
    "SIDEBAR_NOTSELECTED", 
    "SIDEBAR_VEHICLES_AT_SPG", 
    "SIDEBAR_VEHICLES_ENUM", 
    "SIDEBAR_VEHICLES_HEAVYTANK", 
    "SIDEBAR_VEHICLES_LIGHTTANK", 
    "SIDEBAR_VEHICLES_MEDIUMTANK", 
    "SIDEBAR_VEHICLES_SPG", 
    "STATUSPANEL_FREESHEETBTN_LABEL", 
    "STATUSPANEL_FREESHEETS", 
    "STATUSPANEL_PAWNEDSHEETS", 
    "STATUSPANEL_PROCEEDEXECUTION_LABEL", 
    "STATUSPANEL_RESUMECOMPAING_LABEL", 
    "STATUSPANEL_STATUS_ALLDONE", 
    "STATUSPANEL_STATUS_ALLEXCELLENTDONE", 
    "STATUSPANEL_STATUS_FREESHEET", 
    "STATUSPANEL_STATUS_IMPROVE", 
    "STATUSPANEL_STATUS_LOCKED", 
    "STATUSPANEL_STATUS_PAWNED", 
    "STATUSPANEL_STATUS_SELECTTASK", 
    "STATUSPANEL_STATUS_SUSPENDED", 
    "TANKMODULETOOLTIPDATA_ALLIANCE_HELP_BODY", 
    "TANKMODULETOOLTIPDATA_ALLIANCE_INFO", 
    "TANKMODULETOOLTIPDATA_HELP_BODY", 
    "TANKMODULETOOLTIPDATA_HELP_TITLE", 
    "TANKMODULETOOLTIPDATA_INFO", 
    "TANKMODULETOOLTIPDATA_STATUS_ALLIANCE_NOTOBTAINED", 
    "TANKMODULETOOLTIPDATA_STATUS_ALLIANCE_OBTAINED", 
    "TANKMODULETOOLTIPDATA_STATUS_AVAILABLE", 
    "TANKMODULETOOLTIPDATA_STATUS_NOTOBTAINED", 
    "TANKMODULETOOLTIPDATA_STATUS_OBTAINED", 
    "TANKWOMANTOOLTIPDATA_ADVANTAGES_BROTHERHOOD", 
    "TANKWOMANTOOLTIPDATA_ADVANTAGES_NEWPERK", 
    "TANKWOMANTOOLTIPDATA_ADVANTAGES_TITLE", 
    "TANKWOMANTOOLTIPDATA_DESC_BODY", 
    "TANKWOMANTOOLTIPDATA_DESC_TITLE", 
    "TANKWOMANTOOLTIPDATA_SUBTITLE", 
    "TANKWOMANTOOLTIPDATA_TITLE", 
    "TASKDETAILSVIEW_ADDITIONALCONDITIONS", 
    "TASKDETAILSVIEW_BTNLABEL_RETURNAWARDSHEET", 
    "TASKDETAILSVIEW_BTNLABEL_RETURNAWARDSHEETS", 
    "TASKDETAILSVIEW_MAINCONDITIONS", 
    "USEAWARDSHEETWINDOW_ALL_NOVEHICLE_ENUM", 
    "USEAWARDSHEETWINDOW_CANCELBTN", 
    "USEAWARDSHEETWINDOW_INFO", 
    "USEAWARDSHEETWINDOW_LOCKED", 
    "USEAWARDSHEETWINDOW_NEEDAMOUNT", 
    "USEAWARDSHEETWINDOW_PM2_NOVEHICLE", 
    "USEAWARDSHEETWINDOW_REGULAR_NOVEHICLE", 
    "USEAWARDSHEETWINDOW_SHEETSTOTAL", 
    "USEAWARDSHEETWINDOW_SUBMITBTN", 
    "USEAWARDSHEETWINDOW_TITLE", 
    "chainNameByVehicleType", 
    "getAllianceChainTooltipDescr", 
    "getAllianceDetails", 
    "getAllianceName", 
    "getMultiplierDescr", 
    "sheetNoVehicleWarning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.chainNameByVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getAllianceDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getAllianceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getMultiplierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mpType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTS_PROGRESS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DISPLAY_TYPE", 
    "VIEW_TYPE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.QuestsProgressViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "OPTIONS", 
    "TYPE_HIDE", 
    "TYPE_STANDARD", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.QuestsProgressViewType.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.QuestsProgressViewType"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.R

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.SELECTED_QUEST_IN_REPLAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SELECTED_QUEST_IN_REPLAY

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_TabScreenComponent__eventsCache", 
    "_TabScreenComponent__lobbyContext", 
    "_TabScreenComponent__onQuestProgressInited", 
    "_TabScreenComponent__onReplayTimeWarpFinished", 
    "_TabScreenComponent__onReplayTimeWarpStart", 
    "_TabScreenComponent__onSettingsChange", 
    "_TabScreenComponent__setNoQuestsDescription", 
    "_TabScreenComponent__setQuestTrackingData", 
    "_TabScreenComponent__settingsCore", 
    "_buildTabs", 
    "_dispose", 
    "_onToggleVisibility", 
    "_populate", 
    "hasTab", 
    "hasTabs", 
    "onSelectQuest", 
    "onStatsTableVisibiltyToggled", 
    "onToggleVisibility", 
    "sessionProvider", 
    "setActiveTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TabScreenMeta.TabScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onQuestProgressInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onReplayTimeWarpFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onReplayTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__setNoQuestsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__setQuestTrackingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._buildTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (builder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._onToggleVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.hasTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.hasTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.onSelectQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.onStatsTableVisibiltyToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.onToggleVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.setActiveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_questProgressPerformS", 
    "as_resetActiveTabS", 
    "as_setActiveTabS", 
    "as_updateProgressTrackingS", 
    "as_updateTabsS", 
    "onSelectQuest", 
    "onStatsTableVisibiltyToggled"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_questProgressPerformS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_resetActiveTabS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_setActiveTabS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_updateProgressTrackingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_updateTabsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.onSelectQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.onStatsTableVisibiltyToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabsAliases

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTERS", 
    "QUESTS_PROGRESS", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.TabsAliases._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen.TabsAliases"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_TabsBuilder__isBoosterProcessingAvailable", 
    "_TabsBuilder__lobbyContext", 
    "addBoostersTab", 
    "addPersonalQuestsTab", 
    "addStatisticsTab", 
    "getTabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder._TabsBuilder__isBoosterProcessingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.addBoostersTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.addPersonalQuestsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.addStatisticsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder"
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen._logger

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.g_replayEvents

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

### gui.Scaleform.daapi.view.battle.classic.tab_screen.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.tab_screen.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabsAliases - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabsAliases - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabsAliases._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.addPersonalQuestsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder._TabsBuilder__isBoosterProcessingAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.addBoostersTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.addStatisticsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen._TabsBuilder.getTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.TabScreenMeta.TabScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__setQuestTrackingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.onToggleVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._onToggleVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.hasTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onQuestProgressInited (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onReplayTimeWarpFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.hasTabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onReplayTimeWarpStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.onSelectQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.setActiveTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__setNoQuestsDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._TabScreenComponent__onSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent._buildTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenComponent.onStatsTableVisibiltyToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_resetActiveTabS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_updateProgressTrackingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_updateTabsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_questProgressPerformS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.onSelectQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.onStatsTableVisibiltyToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.TabScreenMeta.as_setActiveTabS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.BattleTeamStatsViewLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.BattleTeamStatsViewLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.BattleTeamStatsViewLogger.onViewFinalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QuestsProgressViewType - **INHERITS** -> account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QuestsProgressViewType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.QuestsProgressViewType.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTS_PROGRESS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS.getQPOrangeVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS.getQPSilverVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.tab_screen.QUESTSPROGRESS.getOperationTrackingIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.tab_screen - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)