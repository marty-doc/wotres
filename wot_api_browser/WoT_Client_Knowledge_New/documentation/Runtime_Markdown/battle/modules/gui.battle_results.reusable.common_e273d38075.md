# gui.battle_results.reusable.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable.common
- **Objects:** 65
- **Updated:** 2026-12-02 11:04:39

## Objects

### gui.battle_results.reusable.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "ArenaType", 
    "BattleModifiers", 
    "CommonInfo", 
    "FINISH_REASON", 
    "PlayerInfo", 
    "_CAPS", 
    "_logger", 
    "arena_visitor", 
    "defaultdict", 
    "logging", 
    "preprocessBotName", 
    "shared", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.ARENA_GUI_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers._BattleModifiers__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.reusable.common.BattleModifiers._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.common.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.common.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_CommonInfo__arenaTypeID", 
    "_CommonInfo__arenaVisitor", 
    "_CommonInfo__battleModifiers", 
    "_CommonInfo__bonusCapsOverrides", 
    "_CommonInfo__bots", 
    "_CommonInfo__finishAllPlayersLeft", 
    "_CommonInfo__finishReason", 
    "_CommonInfo__numDefended", 
    "_CommonInfo__winnerTeam", 
    "arenaBonusType", 
    "arenaGuiType", 
    "arenaSubTypeName", 
    "arenaType", 
    "arenaTypeID", 
    "arenaVisitor", 
    "battleModifiers", 
    "canTakeSquadXP", 
    "checkBonusCaps", 
    "finishAllPlayersLeft", 
    "finishReason", 
    "getArenaIcon", 
    "getBotInfo", 
    "getBots", 
    "isSquadSupported", 
    "numDefended", 
    "winnerTeam"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.arenaBonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.arenaGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.arenaSubTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.arenaType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.arenaTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.canTakeSquadXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *bonusCaps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.finishAllPlayersLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.finishReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.getArenaIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.getBotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.getBots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.isSquadSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.CommonInfo.winnerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.FINISH_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AFK", 
    "ALLY_KILLED", 
    "BASE", 
    "DAMAGE_DEALT", 
    "DESTROYED_OBJECTS", 
    "DRAW_RESOLVED_REASONS", 
    "EXTERMINATION", 
    "FAILURE", 
    "FIRST_KILL", 
    "OBJECTIVES_COMPLETED", 
    "OWN_VEHICLE_DESTROYED", 
    "RIGGED_BATTLE", 
    "SURVIVORS_LEFT", 
    "TECHNICAL", 
    "TIMEOUT", 
    "UNKNOWN", 
    "WIN_POINTS", 
    "WIN_POINTS_CAP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_PlayerInfo__clanInfo", 
    "_PlayerInfo__dbID", 
    "_PlayerInfo__fakeName", 
    "_PlayerInfo__igrType", 
    "_PlayerInfo__isTeamKiller", 
    "_PlayerInfo__prebattleID", 
    "_PlayerInfo__realName", 
    "_PlayerInfo__tags", 
    "_PlayerInfo__team", 
    "addTag", 
    "clanAbbrev", 
    "clanDBID", 
    "clanInfo", 
    "dbID", 
    "fakeName", 
    "getFullName", 
    "getRegionCode", 
    "igrType", 
    "isAnonymized", 
    "lobbyContext", 
    "prebattleID", 
    "realName", 
    "squadIndex", 
    "tags", 
    "team"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.addTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.dbID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.fakeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.igrType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.isAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.prebattleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.realName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.PlayerInfo.team

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._CAPS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.common.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.common.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.common.preprocessBotName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.battle_results.reusable.common.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_results.reusable.common.defaultdict - **DECLARES_METHOD** -> gui.battle_results.reusable.common.defaultdict.copy (Runtime class dictionary)
- gui.battle_results.reusable.common - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_results.reusable.common - **IMPORTS** -> gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable.common.CommonInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.CommonInfo.canTakeSquadXP (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.CommonInfo.getBots (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.arenaGuiType (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.CommonInfo.isSquadSupported (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.arenaType (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.arenaTypeID (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.arenaVisitor (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.battleModifiers (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.arenaSubTypeName (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.finishReason (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.arenaBonusType (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.CommonInfo.getArenaIcon (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.CommonInfo.checkBonusCaps (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.winnerTeam (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.CommonInfo.getBotInfo (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.CommonInfo.finishAllPlayersLeft (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **INHERITS** -> gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.tags (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.clanInfo (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.PlayerInfo.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.fakeName (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.igrType (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.realName (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.prebattleID (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.clanAbbrev (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.PlayerInfo.getFullName (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.PlayerInfo.isAnonymized (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.dbID (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.common.PlayerInfo.clanDBID (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.common.PlayerInfo.addTag (Runtime class dictionary)
- gui.battle_results.reusable.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.reusable.common - **IMPORTS** -> gui.battle_control.arena_visitor (Runtime module namespace reference)
- gui.battle_results.reusable.common - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.battle_results.reusable.common._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.common._CAPS.init (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.common._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.common._CAPS.get (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.common._CAPS.check (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable.common._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.reusable.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.reusable.common.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- gui.battle_results.reusable.common.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.get (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.domain (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers._initFromConfig (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.getConstantsModification (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.getVehicleModification (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.retrieveDescr (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.id (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.haveScope (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.descr (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers._initFromDescr (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.haveDomain (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.scope (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers - **DECLARES_METHOD** -> gui.battle_results.reusable.common.BattleModifiers.clearConstantsModifications (Runtime class dictionary)