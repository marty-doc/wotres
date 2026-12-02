# battle_royale.gui.battle_results.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.battle_results.components
- **Objects:** 307
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.battle_results.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_results/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaBonusTypeNameBlock", 
    "BattlePassBlock", 
    "BattleRoyaleArenaNameBlock", 
    "BattleRoyaleDailyBonusFactorBlock", 
    "BattleRoyaleFinancialBlock", 
    "BattleRoyaleFinancialPremBlock", 
    "BattleRoyaleIsPremiumBlock", 
    "BattleRoyaleIsSquadModeBlock", 
    "BattleRoyalePersonalVehicleBlock", 
    "BattleRoyalePlayerBlock", 
    "BattleRoyalePlayerPlaceBlock", 
    "BattleRoyaleRewardsBlock", 
    "BattleRoyaleStatsBlock", 
    "BattleRoyaleStatsItemBlock", 
    "BattleRoyaleTeamStatsBlock", 
    "BattleRoyaleVehicleStatusBlock", 
    "BattleRoyaleVehiclesBlock", 
    "Currency", 
    "DEATH_REASON_ALIVE", 
    "IBattleRoyaleController", 
    "IBattleSessionProvider", 
    "IEventsCache", 
    "IItemsCache", 
    "KilledBySquadParameter", 
    "PersonalPlayerNameBlock", 
    "PersonalVehiclesBlock", 
    "PlaceParameter", 
    "R", 
    "SOLO_ITEMS_ORDER", 
    "SQUAD_ITEMS_ORDER", 
    "SimpleEfficiencyParameter", 
    "StatsItemType", 
    "ValueReplay", 
    "ValueReplayConnector", 
    "WinStatus", 
    "_BRCoinReplayRecords", 
    "_STPCoinReplayRecords", 
    "_THE_BEST_RANK", 
    "_isSquadMode", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "base", 
    "battleResultsConfig", 
    "defaultdict", 
    "dependency", 
    "isBattleRoyale", 
    "isQuestCompleted", 
    "lfilter", 
    "logging", 
    "long", 
    "records", 
    "replaceHyphenToUnderscore", 
    "sort_keys", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattlePassBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "bpTopPoints", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattlePassBlock.bpTopPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattlePassBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattlePassBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattlePassBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "dailyBonusFactor", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.dailyBonusFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleRoyaleFinancialBlock__eventsCache", 
    "_BattleRoyaleFinancialBlock__getCoinsQuestBonus", 
    "_getBrCoins", 
    "_getStpCoins", 
    "brcoin", 
    "credits", 
    "crystal", 
    "setRecord", 
    "stpcoin", 
    "xp"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._BattleRoyaleFinancialBlock__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questProgress, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getBrCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getStpCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.brcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.stpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "credits", 
    "setRecord", 
    "xp"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isObserver", 
    "setRecord", 
    "setVehicle", 
    "vehicleName", 
    "vehicleType"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "achievedLevel", 
    "clanAbbrev", 
    "damage", 
    "databaseID", 
    "hiddenName", 
    "isPersonal", 
    "isPersonalSquad", 
    "kills", 
    "place", 
    "prebattleID", 
    "setRecord", 
    "squadIdx", 
    "userName", 
    "vehicleName", 
    "vehicleType"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.achievedLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.hiddenName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonalSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.place

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.prebattleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.squadIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyalePlayerPlaceBlock__sessionProvider", 
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleRoyaleRewardsBlock__QUESTS_WITH_MEDALS", 
    "_BattleRoyaleRewardsBlock__battleRoyaleController", 
    "_BattleRoyaleRewardsBlock__eventsCache", 
    "_BattleRoyaleRewardsBlock__getAchievementQuestsCondition", 
    "_BattleRoyaleRewardsBlock__getAchievements", 
    "_BattleRoyaleRewardsBlock__getBonuses", 
    "_BattleRoyaleRewardsBlock__getBrAwardTokens", 
    "_BattleRoyaleRewardsBlock__getCompletedQuests", 
    "_BattleRoyaleRewardsBlock__getDailyQuestsCondition", 
    "achievements", 
    "bonuses", 
    "brAwardTokens", 
    "completedQuests", 
    "completedQuestsCount", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievementQuestsCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questProgress, allQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (allQuests, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBrAwardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questProgress, condition, allQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getDailyQuestsCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID, allQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.achievements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.brAwardTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_itemsFactory", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_DEFAULT_ICON", 
    "_ICON_PATH", 
    "_getMaxValue", 
    "_getValue", 
    "_getWreathImage", 
    "_isTop", 
    "maxValue", 
    "setRecord", 
    "type", 
    "value", 
    "wreathImage"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._DEFAULT_ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._ICON_PATH

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getWreathImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._isTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.maxValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.wreathImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyaleVehicleStatusBlock__itemsCache", 
    "isSelfDestroyer", 
    "killer", 
    "setRecord", 
    "vehicleState"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.isSelfDestroyer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.killer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createComponent"
  ], 
  "bases": [
    "gui.battle_results.components.personal.PersonalVehiclesBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock._createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.Currency"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### battle_royale.gui.battle_results.components.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.Currency"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.Currency"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Logic, Vehicles

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Ballistics and Shells, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components

### battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components

### battle_royale.gui.battle_results.components.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### battle_royale.gui.battle_results.components.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### battle_royale.gui.battle_results.components.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### battle_royale.gui.battle_results.components.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IEventsCache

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_results.components.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.KilledBySquadParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getValue", 
    "_isTop"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.KilledBySquadParameter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.KilledBySquadParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.KilledBySquadParameter._isTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.KilledBySquadParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clanAbbrev", 
    "setRecord", 
    "userName"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PersonalVehiclesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createComponent", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.PersonalVehiclesBlock._createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.PersonalVehiclesBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.PersonalVehiclesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.PersonalVehiclesBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.battle_results.components.PlaceParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMaxValue", 
    "_getValue", 
    "_getWreathImage"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PlaceParameter._getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.PlaceParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PlaceParameter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.PlaceParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.PlaceParameter._getWreathImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.PlaceParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.SimpleEfficiencyParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getValue", 
    "_isTop"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.SimpleEfficiencyParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._isTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.SimpleEfficiencyParameter"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.StatsItemType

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.ValueReplay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ADD", 
    "ADDCOEFF", 
    "DIV", 
    "FACTOR", 
    "LAST", 
    "MUL", 
    "SET", 
    "SUB", 
    "SUBCOEFF", 
    "TAG", 
    "_ValueReplay__OPERATORS", 
    "_ValueReplay__addCoeffImpl", 
    "_ValueReplay__checkParam", 
    "_ValueReplay__getFactorValue", 
    "_ValueReplay__opAdd", 
    "_ValueReplay__opAddCoeff", 
    "_ValueReplay__opFactor", 
    "_ValueReplay__opMul", 
    "_ValueReplay__opSet", 
    "_ValueReplay__opSub", 
    "_ValueReplay__opSubCoeff", 
    "_ValueReplay__opTag", 
    "_ValueReplay__setInitial", 
    "_ValueReplay__validate", 
    "addMultipliedValue", 
    "applyFactorToTag", 
    "getDiffForTag", 
    "makeStepCompDescr", 
    "pack", 
    "parseStepCompDescr", 
    "recordName", 
    "subMultipliedValue", 
    "tag", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__addCoeffImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initial, value, coeff, op)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__checkParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__getFactorValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAdd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAddCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opMul

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSub

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSubCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__setInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.addMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.applyFactorToTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.getDiffForTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seekForTagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.makeStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (op, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.parseStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.recordName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.subMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.tag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplay.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ValueReplayConnector__getSecondValueByIndex", 
    "_ValueReplayConnector__getSecondValueByName", 
    "_ValueReplayConnector__splitName", 
    "_battleResults", 
    "_battleResultsStruct", 
    "_bitCoder", 
    "index", 
    "indexToNames", 
    "makeIndex", 
    "parseIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cont, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cont, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__splitName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector.index

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector.indexToNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector.makeIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramIndex, paramSubIndex, secondParamIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.ValueReplayConnector.parseIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components.WinStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.fromWinnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, winnerTeam, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.isDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.isLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.WinStatus.isWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components._BRCoinReplayRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components._STPCoinReplayRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### battle_royale.gui.battle_results.components._THE_BEST_RANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components._isSquadMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### battle_royale.gui.battle_results.components.defaultdict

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

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.defaultdict"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.isBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.isQuestCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, pPrev, pCur)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.battle_results.components.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### battle_royale.gui.battle_results.components.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.long"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.components.long"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_results.components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- battle_royale.gui.battle_results.components._BRCoinReplayRecords - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getMaxValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.type (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.maxValue (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.value (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._ICON_PATH (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._DEFAULT_ICON (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._isTop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.wreathImage (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getWreathImage (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.KilledBySquadParameter - **INHERITS** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.KilledBySquadParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.KilledBySquadParameter._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.KilledBySquadParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.KilledBySquadParameter._isTop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.dailyBonusFactor (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.SimpleEfficiencyParameter - **INHERITS** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.SimpleEfficiencyParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.SimpleEfficiencyParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._isTop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PersonalVehiclesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.PersonalVehiclesBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.PersonalVehiclesBlock._createComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PersonalVehiclesBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.PersonalVehiclesBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.userName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.clanAbbrev (Runtime property descriptor)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.StatsItemType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock - **INHERITS** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.credits (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.xp (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.userName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.databaseID (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleType (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.kills (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonal (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.hiddenName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonalSquad (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.place (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.prebattleID (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.damage (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.achievedLevel (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.clanAbbrev (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.squadIdx (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.getDiffForTag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.ValueReplay.recordName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.tag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.unpack (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.subMultipliedValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.addMultipliedValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.applyFactorToTag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplay.pack (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.long - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.long.conjugate (Runtime class dictionary)
- battle_royale.gui.battle_results.components.long - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.long.bit_length (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.vehicleState (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.isSelfDestroyer (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.killer (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_results.components._STPCoinReplayRecords - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleType (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setVehicle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.isObserver (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_results.components - **IMPORTS** -> gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- battle_royale.gui.battle_results.components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector.index (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector.indexToNames (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__splitName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector.makeIndex (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ValueReplayConnector.parseIndex (Runtime class dictionary)
- battle_royale.gui.battle_results.components.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.battle_results.components.defaultdict - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.defaultdict.copy (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PlaceParameter - **INHERITS** -> battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.PlaceParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.PlaceParameter._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PlaceParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.PlaceParameter._getMaxValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PlaceParameter - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.PlaceParameter._getWreathImage (Runtime class dictionary)
- battle_royale.gui.battle_results.components - **IMPORTS** -> gui.battle_results.reusable.records (Runtime module namespace reference)
- battle_royale.gui.battle_results.components.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.isWin (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.isDraw (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.isValid (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.getStatus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.fromWinnerTeam (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.isLose (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.WinStatus.empty (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievementQuestsCondition (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievements (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getDailyQuestsCondition (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.brAwardTokens (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.bonuses (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBonuses (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuests (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getCompletedQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBrAwardTokens (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.achievements (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuestsCount (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock - **INHERITS** -> gui.battle_results.components.personal.PersonalVehiclesBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock._createComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_results.components.Currency - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.Currency.currencyExternalName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.Currency - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.Currency.currencyInternalName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.Currency - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.Currency.convertExternal (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- battle_royale.gui.battle_results.components.BattlePassBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattlePassBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattlePassBlock.bpTopPoints (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattlePassBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattlePassBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.crystal (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getStpCoins (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.credits (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.stpcoin (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.brcoin (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getBrCoins (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_PROPERTY** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.xp (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock - **DECLARES_METHOD** -> battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._BattleRoyaleFinancialBlock__getCoinsQuestBonus (Runtime class dictionary)