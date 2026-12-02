# gui.battle_results.reusable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:39

## Objects

### gui.battle_results.reusable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AvatarInfo", 
    "AvatarsInfo", 
    "BattlePassProgress", 
    "CommonInfo", 
    "FairplayViolationsInfo", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_WARNING", 
    "PREMIUM_STATE", 
    "PersonalInfo", 
    "PlayerInfo", 
    "PlayersInfo", 
    "ReusableInfoFactory", 
    "SquadBonusInfo", 
    "TeamBasesInfo", 
    "VehicleDetailedInfo", 
    "VehicleSummarizeInfo", 
    "VehiclesInfo", 
    "_CAPS", 
    "_RECORD", 
    "_ReusableInfo", 
    "_TEAM_RESULT", 
    "_createPostbattleSquadFinder", 
    "_fetchRecord", 
    "avatars", 
    "collectPostbattleSquadFinder", 
    "common", 
    "createReusableInfo", 
    "dependency", 
    "economics_records", 
    "extension_utils", 
    "getAccountDatabaseID", 
    "personal", 
    "players", 
    "records", 
    "shared", 
    "sort_keys", 
    "squad_finder", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ARENA_BONUS_TYPE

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

### gui.battle_results.reusable.AvatarInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_AvatarInfo__accRank", 
    "_AvatarInfo__avatarDamageDealt", 
    "_AvatarInfo__avatarDamaged", 
    "_AvatarInfo__avatarKills", 
    "_AvatarInfo__badge", 
    "_AvatarInfo__badgesInfo", 
    "_AvatarInfo__extInfo", 
    "_AvatarInfo__fairplayViolations", 
    "_AvatarInfo__prevAccRank", 
    "_AvatarInfo__suffixBadge", 
    "_AvatarInfo__totalDamaged", 
    "accRank", 
    "avatarDamageDealt", 
    "avatarDamaged", 
    "avatarKills", 
    "badge", 
    "extensionInfo", 
    "getFullBadgeInfo", 
    "hasPenalties", 
    "prevAccRank", 
    "suffixBadge", 
    "totalDamaged"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.accRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.avatarDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.avatarDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.avatarKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.badge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.extensionInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.getFullBadgeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.hasPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.prevAccRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.suffixBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarInfo.totalDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AvatarsInfo__avatars", 
    "_AvatarsInfo__bonusType", 
    "getAvatarInfo"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.AvatarsInfo.getAvatarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.AvatarsInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_BattlePassProgress__BATTLE_PASS_POINTS", 
    "_BattlePassProgress__battlePassController", 
    "_BattlePassProgress__eventsCache", 
    "_BattlePassProgress__getRewardType", 
    "_BattlePassProgress__initExtendedData", 
    "_BattlePassProgress__isQuestCompleted", 
    "availablePoints", 
    "battlePassComplete", 
    "bonusCapPoints", 
    "bpTopExternalPoints", 
    "bpTopExternalPointsTotalAmount", 
    "bpTopPoints", 
    "currentChapterID", 
    "getCurrentLevel", 
    "getCurrentLevelPoints", 
    "getLevelAwards", 
    "getLevelAwardsByType", 
    "getMaxLevelPoints", 
    "getPointsDiff", 
    "getPreviousLevel", 
    "hasBattlePass", 
    "hasProgress", 
    "isApplied", 
    "isDone", 
    "isLevelMax", 
    "isLevelReached", 
    "pointsAux", 
    "previousChapterID", 
    "questPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__initExtendedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__isQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_, previousProgress, currentProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.reusable.BattlePassProgress.availablePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.battlePassComplete

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.bonusCapPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.bpTopExternalPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.bpTopExternalPointsTotalAmount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.bpTopPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.currentChapterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getCurrentLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getLevelAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getLevelAwardsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getMaxLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getPointsDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.getPreviousLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.hasBattlePass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.isApplied

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.isDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.isLevelMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.isLevelReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.pointsAux

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.previousChapterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.BattlePassProgress.questPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.reusable.CommonInfo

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

### gui.battle_results.reusable.CommonInfo.arenaBonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.arenaGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.arenaSubTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.arenaType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.arenaTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.canTakeSquadXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *bonusCaps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.finishAllPlayersLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.finishReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.getArenaIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.getBotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.getBots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.isSquadSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.CommonInfo.winnerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_penaltiesInPercent", 
    "_penaltiesMask", 
    "_violationsMask", 
    "_warningsMask", 
    "getPenaltyDetails", 
    "getPenaltyName", 
    "getViolationName", 
    "getWarningName", 
    "hasPenalties", 
    "hasViolations", 
    "hasWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo.getViolationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo.getWarningName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.FairplayViolationsInfo.hasPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo.hasViolations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.FairplayViolationsInfo.hasWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.IItemsCache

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

### gui.battle_results.reusable.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_results.reusable.ILobbyContext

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

### gui.battle_results.reusable.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.reusable.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.reusable.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.reusable.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.PREMIUM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BOUGHT", 
    "BUY_ENABLED", 
    "HAS_ALREADY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "_PersonalInfo__PM2Progress", 
    "_PersonalInfo__avatar", 
    "_PersonalInfo__c11nProgress", 
    "_PersonalInfo__collectRequiredData", 
    "_PersonalInfo__dogTags", 
    "_PersonalInfo__goldBankGain", 
    "_PersonalInfo__isAddXPBonusApplied", 
    "_PersonalInfo__isObserver", 
    "_PersonalInfo__isTeamKiller", 
    "_PersonalInfo__isWotPlus", 
    "_PersonalInfo__lifeTimeInfo", 
    "_PersonalInfo__premiumMask", 
    "_PersonalInfo__prestigeResults", 
    "_PersonalInfo__progressiveReward", 
    "_PersonalInfo__questTokensConvertion", 
    "_PersonalInfo__questTokensCount", 
    "_PersonalInfo__questsProgress", 
    "_PersonalInfo__rankInfo", 
    "_PersonalInfo__vehicles", 
    "_PersonalInfo__wotPlusTier", 
    "_PersonalInfo__xpProgress", 
    "_economicsRecords", 
    "avatar", 
    "getAchievements", 
    "getBaseCreditsRecords", 
    "getBaseXPRecords", 
    "getC11nProgress", 
    "getCreditsDiff", 
    "getCrystalDetailsRecords", 
    "getCrystalRecords", 
    "getDogTagsProgress", 
    "getGoldBankGain", 
    "getLifeTimeInfo", 
    "getMoneyRecords", 
    "getPM2Progress", 
    "getPremiumCreditsRecords", 
    "getPremiumXPAddRecords", 
    "getPremiumXPRecords", 
    "getPrestigeResults", 
    "getProgressiveReward", 
    "getQuestTokensConvertion", 
    "getQuestTokensCount", 
    "getQuestsProgress", 
    "getRankInfo", 
    "getTmenXPRecords", 
    "getVehicleCDsIterator", 
    "getVehicleItemsIterator", 
    "getXPDiff", 
    "getXPRecords", 
    "hasAnyPremium", 
    "isAddXPBonusApplied", 
    "isObserver", 
    "isPremium", 
    "isPremiumPlus", 
    "isPremiumVIP", 
    "isTeamKiller", 
    "isWotPlus", 
    "itemsCache", 
    "updateXPEarnings", 
    "wotPlusTier", 
    "xpProgress"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo._PersonalInfo__collectRequiredData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.PersonalInfo.getBaseCreditsRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.PersonalInfo.getBaseXPRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getC11nProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getCreditsDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.PersonalInfo.getCrystalDetailsRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getCrystalRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getDogTagsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getGoldBankGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getLifeTimeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getMoneyRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getPM2Progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getPremiumCreditsRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.getPremiumXPAddRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.getPremiumXPRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.getPrestigeResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.PersonalInfo.getQuestTokensConvertion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.reusable.PersonalInfo.getQuestTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.reusable.PersonalInfo.getQuestsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.reusable.PersonalInfo.getRankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getTmenXPRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getVehicleCDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.PersonalInfo.getVehicleItemsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.PersonalInfo.getXPDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.getXPRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.hasAnyPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.isAddXPBonusApplied

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.reusable.PersonalInfo.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.isPremiumPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.isPremiumVIP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable.PersonalInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.updateXPEarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraXPData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.wotPlusTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PersonalInfo.xpProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo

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

### gui.battle_results.reusable.PlayerInfo.addTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.dbID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.fakeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.igrType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.isAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.prebattleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.realName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayerInfo.team

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PlayersInfo__players", 
    "getFirstAllyClan", 
    "getFirstEnemyClan", 
    "getPlayerInfo", 
    "getPlayerInfoIterator", 
    "makePlayerInfo", 
    "setSquadIndex"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo.getFirstAllyClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayersInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo.getFirstEnemyClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayersInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayersInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo.getPlayerInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayersInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo.makePlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dbID=0, realName=, fakeName=, isEnemy=False, wasInBattle=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayersInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.PlayersInfo.setSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.PlayersInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.Keys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.addForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, key, infoCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.avatarInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.avatarsInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.commonInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.fairplayViolationForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.personalInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.playerInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.playersInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.setDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, defaults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.squadBonusInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.teamBasesInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.ReusableInfoFactory.vehiclesInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.SquadBonusInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SquadBonusInfo__joinedOnArena", 
    "_SquadBonusInfo__size", 
    "_SquadBonusInfo__vehicles", 
    "eventsCache", 
    "getSquadFlags", 
    "getVehiclesLevelsDistance", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.SquadBonusInfo.getSquadFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.SquadBonusInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.SquadBonusInfo.getVehiclesLevelsDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.SquadBonusInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.TeamBasesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TeamBasesInfo__capturePoints", 
    "_TeamBasesInfo__droppedCapturePoints", 
    "capturePoints", 
    "droppedCapturePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.TeamBasesInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.TeamBasesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.TeamBasesInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.TeamBasesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleDetailedInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 113, 
  "attribute_names": [
    "_achievedLevel", 
    "_achievementsIDs", 
    "_artilleryFortEquipDamageDealt", 
    "_capturePoints", 
    "_critsInfo", 
    "_damageAssistedRadio", 
    "_damageAssistedStun", 
    "_damageAssistedTrack", 
    "_damageBlockedByArmor", 
    "_damageDealt", 
    "_damaged", 
    "_deathCount", 
    "_destructiblesDamageDealt", 
    "_destructiblesNumDestroyed", 
    "_directEnemyHits", 
    "_directHits", 
    "_directHitsReceived", 
    "_droppedCapturePoints", 
    "_equipmentDamageAssisted", 
    "_equipmentDamageDealt", 
    "_explosionHits", 
    "_explosionHitsReceived", 
    "_fire", 
    "_isKilledByTeamKiller", 
    "_isTeamKiller", 
    "_killerID", 
    "_kills", 
    "_mileage", 
    "_noDamageDirectHitsReceived", 
    "_numDefended", 
    "_numRecovered", 
    "_piercingEnemyHits", 
    "_piercings", 
    "_piercingsReceived", 
    "_respawns", 
    "_rickochetsReceived", 
    "_rollouts", 
    "_setSharedRecords", 
    "_shots", 
    "_sniperDamageDealt", 
    "_spotted", 
    "_stunDuration", 
    "_stunNum", 
    "_targetKills", 
    "_tdamageDealt", 
    "_tkills", 
    "_vehicle", 
    "_vehicleNumCaptured", 
    "_xp", 
    "_xpForAssist", 
    "_xpForAttack", 
    "_xpOther", 
    "_xpPenalty", 
    "achievedLevel", 
    "achievementsIDs", 
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "haveInteractionDetails", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "makeForEnemy", 
    "makeForVehicle", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo._setSharedRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, info, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.achievedLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.achievementsIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.artilleryFortEquipDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleDetailedInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.critsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.critsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedRadio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleDetailedInfo.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.damaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.deathCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.destructiblesDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.directEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.directHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.haveInteractionDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.makeForEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.makeForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.numCaptured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.numDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.numRecovered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.piercingEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.piercings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.rickochetsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.rollouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleDetailedInfo.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.targetKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.tdamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.xpForAssist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.xpForAttack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.xpOther

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleDetailedInfo.xpPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "_VehicleSummarizeInfo__avatar", 
    "_VehicleSummarizeInfo__vehicles", 
    "_accumulate", 
    "_collectToDict", 
    "_collectToSet", 
    "_findFirstNoZero", 
    "_findMaxInt", 
    "_getAtrributeGenerator", 
    "achievementsIDs", 
    "addAvatarInfo", 
    "addVehicleInfo", 
    "artilleryFortEquipDamageDealt", 
    "avatar", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "deathReason", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getAchievements", 
    "getVehiclesIterator", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "vehicles", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo._accumulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo._collectToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo._collectToSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo._findFirstNoZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo._findMaxInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo._getAtrributeGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.achievementsIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.addAvatarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleSummarizeInfo.artilleryFortEquipDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleSummarizeInfo.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.critsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.critsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedRadio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleSummarizeInfo.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.damaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.deathCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.destructiblesDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.directEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.directHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.getVehiclesIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.numCaptured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.numDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.numRecovered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.piercingEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.piercings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.rickochetsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.rollouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehicleSummarizeInfo.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.targetKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.tdamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.xpForAssist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.xpForAttack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.xpOther

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehicleSummarizeInfo.xpPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehiclesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehiclesInfo__accountToVehicleID", 
    "_VehiclesInfo__bonusType", 
    "_VehiclesInfo__details", 
    "_VehiclesInfo__getVehicleSummarize", 
    "_VehiclesInfo__vehicleToAccountID", 
    "_VehiclesInfo__vehicles", 
    "getAIBotVehicleSummarizeInfo", 
    "getAccountDBID", 
    "getVehicleID", 
    "getVehicleInfo", 
    "getVehicleSummarizeInfo", 
    "itemsCache"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehiclesInfo._VehiclesInfo__getVehicleSummarize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, player, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehiclesInfo.getAIBotVehicleSummarizeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, player, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehiclesInfo.getAccountDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.VehiclesInfo.getVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehiclesInfo.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.VehiclesInfo.getVehicleSummarizeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable._CAPS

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

### gui.battle_results.reusable._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_ReusableInfo__arenaUniqueID", 
    "_ReusableInfo__avatars", 
    "_ReusableInfo__battlePassProgress", 
    "_ReusableInfo__clientIndex", 
    "_ReusableInfo__common", 
    "_ReusableInfo__findSquads", 
    "_ReusableInfo__isAddXPBonusApplied", 
    "_ReusableInfo__personal", 
    "_ReusableInfo__players", 
    "_ReusableInfo__premiumPlusState", 
    "_ReusableInfo__premiumState", 
    "_ReusableInfo__squadFinder", 
    "_ReusableInfo__vehicles", 
    "arenaUniqueID", 
    "avatars", 
    "battlePassProgress", 
    "bonusType", 
    "canResourceBeFaded", 
    "canUpgradeToPremium", 
    "canUpgradeToPremiumPlus", 
    "clientIndex", 
    "common", 
    "getAllPlayersIterator", 
    "getAvatarInfo", 
    "getBiDirectionTeamsIterator", 
    "getPersonalDetailsIterator", 
    "getPersonalSquadFlags", 
    "getPersonalTeam", 
    "getPersonalTeamResult", 
    "getPersonalVehiclesInfo", 
    "getPlayerInfo", 
    "getPlayerInfoByVehicleID", 
    "hasAnyPremiumInPostBattle", 
    "isAddXPBonusApplied", 
    "isPersonalTeamWin", 
    "isPostBattlePremium", 
    "isPostBattlePremiumPlus", 
    "isPremiumBought", 
    "isPremiumPlusBought", 
    "isSquadSupported", 
    "isStunEnabled", 
    "isWotPlusInPostBattle", 
    "itemsCache", 
    "lobbyContext", 
    "personal", 
    "players", 
    "premiumPlusState", 
    "premiumState", 
    "updateXPEarnings", 
    "vehicles", 
    "wasInBattle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo._ReusableInfo__findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.avatars

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.battlePassProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.bonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.canResourceBeFaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.reusable._ReusableInfo.canUpgradeToPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.canUpgradeToPremiumPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.clientIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.common

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getAllPlayersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getAvatarInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getBiDirectionTeamsIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getPersonalDetailsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getPersonalSquadFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getPersonalTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getPersonalTeamResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getPersonalVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable._ReusableInfo.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.getPlayerInfoByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.hasAnyPremiumInPostBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.isAddXPBonusApplied

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.isPersonalTeamWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.isPostBattlePremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.isPostBattlePremiumPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.isPremiumBought

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.isPremiumPlusBought

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.isSquadSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.isStunEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.isWotPlusInPostBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.personal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.players

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.premiumPlusState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.premiumState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.reusable._ReusableInfo.updateXPEarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalXPValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._ReusableInfo.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable._ReusableInfo.wasInBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._createPostbattleSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable._fetchRecord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (results, recordName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.collectPostbattleSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.createReusableInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (results)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.economics_records (Runtime module namespace reference)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.vehicles (Runtime module namespace reference)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_control.arena_info.squad_finder (Runtime module namespace reference)
- gui.battle_results.reusable.PlayersInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.PlayersInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayersInfo.getPlayerInfoIterator (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayersInfo.getFirstEnemyClan (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayersInfo.makePlayerInfo (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayersInfo.getFirstAllyClan (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayersInfo.setSquadIndex (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayersInfo.getPlayerInfo (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo - **INHERITS** -> gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.tags (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.clanInfo (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayerInfo.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.fakeName (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.igrType (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.realName (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.prebattleID (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.clanAbbrev (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayerInfo.getFullName (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayerInfo.isAnonymized (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.dbID (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PlayerInfo.clanDBID (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PlayerInfo.addTag (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.vehicles (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isSquadSupported (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isWotPlusInPostBattle (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isStunEnabled (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.isPersonalTeamWin (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.bonusType (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isPremiumPlusBought (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.battlePassProgress (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.wasInBattle (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isPostBattlePremium (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo._ReusableInfo__findSquads (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.personal (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getAllPlayersIterator (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isAddXPBonusApplied (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.hasAnyPremiumInPostBattle (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPlayerInfoByVehicleID (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.clientIndex (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPlayerInfo (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.canUpgradeToPremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPersonalVehiclesInfo (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.updateXPEarnings (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isPremiumBought (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPersonalDetailsIterator (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPersonalSquadFlags (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPersonalTeam (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.premiumPlusState (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.canResourceBeFaded (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.premiumState (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.arenaUniqueID (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.players (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.isPostBattlePremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.avatars (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getPersonalTeamResult (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.common (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getBiDirectionTeamsIterator (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_METHOD** -> gui.battle_results.reusable._ReusableInfo.getAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable._ReusableInfo.canUpgradeToPremium (Runtime property descriptor)
- gui.battle_results.reusable.FairplayViolationsInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.hasViolations (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.getViolationName (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyName (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyDetails (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.hasWarnings (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.FairplayViolationsInfo.getWarningName (Runtime class dictionary)
- gui.battle_results.reusable.AvatarInfo - **INHERITS** -> gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.avatarKills (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.AvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.suffixBadge (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.totalDamaged (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.prevAccRank (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.avatarDamaged (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.accRank (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.avatarDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.AvatarInfo.getFullBadgeInfo (Runtime class dictionary)
- gui.battle_results.reusable.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.AvatarInfo.badge (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.reusable.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.reusable.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.reusable.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.reusable.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.reusable._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable._CAPS.init (Runtime class dictionary)
- gui.battle_results.reusable._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.reusable._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable._CAPS.get (Runtime class dictionary)
- gui.battle_results.reusable._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable._CAPS.check (Runtime class dictionary)
- gui.battle_results.reusable._CAPS - **DECLARES_METHOD** -> gui.battle_results.reusable._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.records (Runtime module namespace reference)
- gui.battle_results.reusable.SquadBonusInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.SquadBonusInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.SquadBonusInfo.getSquadFlags (Runtime class dictionary)
- gui.battle_results.reusable.SquadBonusInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.SquadBonusInfo.getVehiclesLevelsDistance (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **INHERITS** -> gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo.addAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo._accumulate (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo.addVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo._findFirstNoZero (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo._findMaxInt (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo._getAtrributeGenerator (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo._collectToDict (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo.getVehiclesIterator (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.vehicles (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleSummarizeInfo._collectToSet (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.extension_utils (Runtime module namespace reference)
- gui.battle_results.reusable.CommonInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.CommonInfo.canTakeSquadXP (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.CommonInfo.getBots (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.arenaGuiType (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.CommonInfo.isSquadSupported (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.arenaType (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.arenaTypeID (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.arenaVisitor (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.battleModifiers (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.arenaSubTypeName (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.finishReason (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.arenaBonusType (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.CommonInfo.getArenaIcon (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.CommonInfo.checkBonusCaps (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.winnerTeam (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.CommonInfo.getBotInfo (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.CommonInfo.finishAllPlayersLeft (Runtime property descriptor)
- gui.battle_results.reusable.PREMIUM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.VehiclesInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehiclesInfo.getVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehiclesInfo.getVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehiclesInfo._VehiclesInfo__getVehicleSummarize (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehiclesInfo.getAccountDBID (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehiclesInfo.getAIBotVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehiclesInfo.getVehicleID (Runtime class dictionary)
- gui.battle_results.reusable.AvatarsInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.AvatarsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.AvatarsInfo.getAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.personal (Runtime module namespace reference)
- gui.battle_results.reusable.TeamBasesInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.TeamBasesInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.TeamBasesInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.TeamBasesInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.TeamBasesInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.players (Runtime module namespace reference)
- gui.battle_results.reusable.ReusableInfoFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.Keys (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.avatars (Runtime module namespace reference)
- gui.battle_results.reusable - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_results.reusable - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable.PersonalInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getC11nProgress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isObserver (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getTmenXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getGoldBankGain (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.xpProgress (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getLifeTimeInfo (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isPremiumVIP (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getQuestsProgress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getPremiumCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getVehicleItemsIterator (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getRankInfo (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isPremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getBaseCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getQuestTokensCount (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getCrystalRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isPremium (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.updateXPEarnings (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getVehicleCDsIterator (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getPM2Progress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getCreditsDiff (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getPremiumXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isWotPlus (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getQuestTokensConvertion (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.wotPlusTier (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getDogTagsProgress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getPrestigeResults (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getPremiumXPAddRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getBaseXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.hasAnyPremium (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getCrystalDetailsRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getMoneyRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.PersonalInfo.isAddXPBonusApplied (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo.getXPDiff (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.PersonalInfo._PersonalInfo__collectRequiredData (Runtime class dictionary)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.common (Runtime module namespace reference)
- gui.battle_results.reusable.VehicleDetailedInfo - **INHERITS** -> gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleDetailedInfo.makeForEnemy (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleDetailedInfo.makeForVehicle (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleDetailedInfo.haveInteractionDetails (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.achievedLevel (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.VehicleDetailedInfo._setSharedRecords (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable - **IMPORTS** -> gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.reusable._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable._TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.BattlePassProgress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.bpTopPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.battlePassComplete (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getCurrentLevelPoints (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.hasBattlePass (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__initExtendedData (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.bonusCapPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getCurrentLevel (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.questPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getLevelAwardsByType (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getPreviousLevel (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getPointsDiff (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.pointsAux (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.isLevelReached (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__getRewardType (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.bpTopExternalPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.bpTopExternalPointsTotalAmount (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__isQuestCompleted (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.hasProgress (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.isLevelMax (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.previousChapterID (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.isApplied (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.currentChapterID (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getMaxLevelPoints (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.getLevelAwards (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_METHOD** -> gui.battle_results.reusable.BattlePassProgress.isDone (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress - **DECLARES_PROPERTY** -> gui.battle_results.reusable.BattlePassProgress.availablePoints (Runtime property descriptor)
- gui.battle_results.reusable.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.reusable.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.reusable.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.reusable.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.reusable.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)