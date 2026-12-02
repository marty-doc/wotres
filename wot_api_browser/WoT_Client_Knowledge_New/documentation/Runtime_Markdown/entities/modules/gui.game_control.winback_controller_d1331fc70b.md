# gui.game_control.winback_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.winback_controller
- **Objects:** 169
- **Updated:** 2026-12-02 11:05:35

## Objects

### gui.game_control.winback_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/winback_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "Configs", 
    "DEFAULT_CHAIN_VERSION", 
    "Enum", 
    "Event", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWinbackController", 
    "TOKEN_TO_REWARD_MAPPING", 
    "Winback", 
    "WinbackController", 
    "WinbackQuestTypes", 
    "_WinbackState", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getIdxFromQuestID", 
    "getLanguageCode", 
    "getLevelFromSelectableToken", 
    "getNonCompensationToken", 
    "getWinbackSetting", 
    "setWinbackSetting", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.winback_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.winback_controller.DEFAULT_CHAIN_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.winback_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.winback_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.winback_controller.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.winback_controller.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.winback_controller.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.winback_controller.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.winback_controller.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.Winback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_WinbackController__addListeners", 
    "_WinbackController__clearListeners", 
    "_WinbackController__eventsCache", 
    "_WinbackController__getConfigWinbackChains", 
    "_WinbackController__getWinbackBattlesCountToken", 
    "_WinbackController__getWinbackChainToken", 
    "_WinbackController__hasAccessToken", 
    "_WinbackController__hasModeAccessToken", 
    "_WinbackController__hasPromoToken", 
    "_WinbackController__initQuestsChain", 
    "_WinbackController__itemsCache", 
    "_WinbackController__lobbyContext", 
    "_WinbackController__onServerSettingsUpdate", 
    "_WinbackController__state", 
    "_WinbackController__updateQuestsChain", 
    "_WinbackController__updateState", 
    "_WinbackController__updateWinbackSettings", 
    "fini", 
    "getPossibleQuestsNames", 
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IWinbackController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__clearListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__getConfigWinbackChains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackBattlesCountToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackChainToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__hasModeAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__hasPromoToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__initQuestsChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackController._WinbackController__onServerSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.winback_controller.WinbackController._WinbackController__updateQuestsChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackController._WinbackController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController._WinbackController__updateWinbackSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.winback_controller.WinbackController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.getPossibleQuestsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.winback_controller.WinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.winback_controller.WinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.winback_controller.WinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.winback_controller.WinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.winback_controller.WinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.WinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackQuestTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPENSATION", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.WinbackQuestTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller.WinbackQuestTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller._WinbackState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller._WinbackState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.winback_controller._WinbackState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.getIdxFromQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.winback_controller.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.winback_controller.getLevelFromSelectableToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.getNonCompensationToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.getWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.setWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.winback_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.winback_controller._WinbackState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.winback_controller._WinbackState - **DECLARES_METHOD** -> gui.game_control.winback_controller._WinbackState._member_type_ (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.winback_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.winback_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.winback_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.winback_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.Enum - **DECLARES_METHOD** -> gui.game_control.winback_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.winback_controller.Enum - **DECLARES_METHOD** -> gui.game_control.winback_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.winback_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.winback_controller.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isFinished (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.getQuestType (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.game_control.winback_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.winback_controller.WinbackController - **INHERITS** -> skeletons.gui.game_control.IWinbackController (Runtime class __bases__)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.getPossibleQuestsNames (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.WinbackController.winbackPromoURL (Runtime property descriptor)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__updateState (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.fini (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__getConfigWinbackChains (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.getQuestType (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__hasPromoToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__addListeners (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.getQuestIdx (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isWinbackQuest (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.WinbackController.winbackQuests (Runtime property descriptor)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__initQuestsChain (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackChainToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isPromoEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isModeAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.parseOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.isFinished (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__hasModeAccessToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.onDisconnected (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__updateQuestsChain (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__clearListeners (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__onServerSettingsUpdate (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__updateWinbackSettings (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__hasAccessToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_PROPERTY** -> gui.game_control.winback_controller.WinbackController.winbackConfig (Runtime property descriptor)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackBattlesCountToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.winback_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.winback_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.winback_controller.Configs - **DECLARES_METHOD** -> gui.game_control.winback_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackQuestTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.winback_controller.WinbackQuestTypes - **DECLARES_METHOD** -> gui.game_control.winback_controller.WinbackQuestTypes._member_type_ (Runtime class dictionary)