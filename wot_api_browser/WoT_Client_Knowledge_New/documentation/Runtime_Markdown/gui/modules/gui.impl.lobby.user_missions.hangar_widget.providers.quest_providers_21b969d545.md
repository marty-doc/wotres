# gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers
- **Objects:** 179
- **Updated:** 2026-12-02 11:13:47

## Objects

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ConfigKeys", 
    "DailyQuestMissionItem", 
    "DailyQuestProvider", 
    "IEventsCache", 
    "IHangarGuiController", 
    "IItemsCache", 
    "MissionItem", 
    "PREMIUM_TYPE", 
    "PremMissionsSortKey", 
    "PremiumDailyQuestMissionItem", 
    "PremiumQuestProvider", 
    "Quest", 
    "QuestProviderBase", 
    "WeeklyQuestMissionItem", 
    "WeeklyQuestProvider", 
    "WeightsModel", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "isDailyQuestsEnable", 
    "isPremiumQuestsEnable", 
    "isWeeklyQuestsEnable", 
    "logging", 
    "typing", 
    "umgConfigSchema"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ConfigKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "PREMIUM_DAILY", 
    "REGULAR_DAILY", 
    "WEEKLY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TYPE", 
    "countdown", 
    "difficulty", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "setItemType"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.countdown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ITEM", 
    "_KEY", 
    "_checkEnabled", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Statistics and Analytics, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_isCompleted", 
    "_rawData", 
    "countdown", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "isCompleted", 
    "itemId", 
    "itemType", 
    "rawData", 
    "secondaryKey", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.countdown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.isCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.rawData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "item"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TYPE", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_checkEnabled", 
    "_itemsCache", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider"
}

**Additional Topics:** Missions and Objectives, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_QuestProviderBase__hangarGuiCtrl", 
    "_checkBonusCaps", 
    "_checkEnabled", 
    "_setCompletedState", 
    "_setPacker", 
    "_setRawData", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCaps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setCompletedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, raw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, raw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TYPE", 
    "_commonConditionId", 
    "_questId", 
    "_specialConditionIds", 
    "commonConditionId", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "specialConditionIds"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.commonConditionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.specialConditionIds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ITEM", 
    "_KEY", 
    "_checkEnabled", 
    "_setConditions", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._setConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, raw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "_weightByName", 
    "getWeightByName", 
    "weights"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel.getWeightByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers._logger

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.isDailyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.isPremiumQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.isWeeklyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setRawData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setCompletedState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkBonusCaps (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey._cmp (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider._ITEM (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel.getWeightByName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.setItemType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.rawData (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ConfigKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._setConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._ITEM (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.commonConditionId (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.specialConditionIds (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParentsName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParentsName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.postBattleInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.linkedActions (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._bonusDecorator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.shouldBeShown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompensationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getGroupType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.showMissionAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasBonusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonusCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getUserType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getConditionsDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getRawBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers - **IMPORTS** -> typing (Runtime module namespace reference)