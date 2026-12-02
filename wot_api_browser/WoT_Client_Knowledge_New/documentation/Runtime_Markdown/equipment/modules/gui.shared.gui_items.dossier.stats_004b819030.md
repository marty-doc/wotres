# gui.shared.gui_items.dossier.stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.stats
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:44

## Objects

### gui.shared.gui_items.dossier.stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "ACHIEVEMENT_MODE", 
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_SECTIONS_INDICES", 
    "ACHIEVEMENT_SECTIONS_ORDER", 
    "ARENA_BONUS_TYPE", 
    "AccountClanStatsBlock", 
    "AccountCompanyStatsBlock", 
    "AccountDossierStats", 
    "AccountEpicBattleStatsBlock", 
    "AccountEpicRandomStatsBlock", 
    "AccountFalloutStatsBlock", 
    "AccountFortBattlesStatsBlock", 
    "AccountFortSortiesStatsBlock", 
    "AccountHistoricalStatsBlock", 
    "AccountPrestigeStatsBlock", 
    "AccountRandomStatsBlock", 
    "AccountRankedStatsBlock", 
    "AccountRated7x7StatsBlock", 
    "AccountSTVehStatsBlock", 
    "AccountSeasonRated7x7StatsBlock", 
    "AccountTeam7x7StatsBlock", 
    "AccountTotalStatsBlock", 
    "BattleRoyaleAccountStatsBase", 
    "BattleRoyaleSoloBlock", 
    "BattleRoyaleSquadBlock", 
    "BattleRoyaleVehicleStats", 
    "ClanStatsBlock", 
    "ClubDossierStats", 
    "ClubGlobalStatsBlock", 
    "ClubMemberDossierStats", 
    "ClubTotalStats", 
    "CompanyStatsBlock", 
    "EpicBattleStatsBlock", 
    "EpicRandomStatsBlock", 
    "FalloutStatsBlock", 
    "FortBattlesInClanStatsBlock", 
    "FortBattlesStatsBlock", 
    "FortDossierStats", 
    "FortGlobalStatsBlock", 
    "FortRegionBattlesStats", 
    "FortRegionSortiesStats", 
    "FortSortiesInClanStatsBlock", 
    "FortSortiesStatsBlock", 
    "GlobalMapAbsoluteBlock", 
    "GlobalMapChampionBlock", 
    "GlobalMapCommon", 
    "GlobalMapMiddleBlock", 
    "GlobalMapTotalStatsBlock", 
    "GlobalStatsBlock", 
    "HistoricalStatsBlock", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "OrderedDict", 
    "PrestigeVehiclesDossiersCut", 
    "RandomStatsBlock", 
    "RankedStatsBlock", 
    "Rated7x7Stats", 
    "SeasonRankedStatsBlock", 
    "SoftException", 
    "TankmanDossierStats", 
    "TankmanTotalStatsBlock", 
    "Team7x7StatsBlock", 
    "TotalAccountRanked10x10StatsBlock", 
    "TotalAccountRankedStatsBlock", 
    "TotalStatsBlock", 
    "UNAVAILABLE_MARKS_OF_MASTERY", 
    "VEHICLE_STATS", 
    "VehRanked10x10StatsBlock", 
    "VehRankedStatsBlock", 
    "VehicleDossierStats", 
    "_7X7_AVAILABLE_RANGE", 
    "_ACTION_SECTION", 
    "_AchievementsBlock", 
    "_BATTLE_SECTION", 
    "_Battle2StatsBlock", 
    "_BattleStatsBlock", 
    "_CommonBattleStatsBlock", 
    "_CommonStatsBlock", 
    "_DossierStats", 
    "_EPIC_SECTION", 
    "_FALLOUT_AVAILABLE_RANGE", 
    "_FalloutStatsBlock", 
    "_GlobalMapAccountStatsBlock", 
    "_GlobalMapStatsBlock", 
    "_MapStatsBlock", 
    "_MaxAvatarFalloutStatsBlock", 
    "_MaxFalloutStatsBlock", 
    "_MaxRandomStatsBlock", 
    "_MaxRandomVehicleStatsBlock", 
    "_MaxStatsBlock", 
    "_MaxVehicleStatsBlock", 
    "_NEAREST_ACHIEVEMENTS_COUNT", 
    "_RankedSeasonsStatsBlock", 
    "_SequenceAchieveFactory", 
    "_StatsBlock", 
    "_StatsBlockAbstract", 
    "_StatsMaxBlock", 
    "_StoredRankedSeasonsStatsBlock", 
    "_StoredVehRankedSeasonsStatsBlock", 
    "_TOP_ACHIEVEMENTS", 
    "_VehiclesStatsBlock", 
    "_logger", 
    "_nearestSortKey", 
    "absolute_import", 
    "collections", 
    "constants", 
    "decimal_round", 
    "defaultdict", 
    "dependency", 
    "division", 
    "getAchieveSection", 
    "getAchievementFactory", 
    "getAvailableNationsNames", 
    "getAvailableVehicleTypes", 
    "iteritems", 
    "itertools", 
    "itervalues", 
    "layouts", 
    "lmap", 
    "logging", 
    "makeAchievesStorageName", 
    "mark_of_mastery", 
    "namedtuple", 
    "nations", 
    "range", 
    "round_py2_style", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.ACHIEVEMENT_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "EPIC_BATTLE", 
    "HISTORICAL", 
    "RANDOM", 
    "RANKED", 
    "RATED_7X7", 
    "TEAM_7X7"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.stats.ACHIEVEMENT_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.stats.AccountClanStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.AccountCompanyStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_AccountDossierStats__itemsCache", 
    "getBattleRoyaleSoloStats", 
    "getBattleRoyaleSquadStats", 
    "getClanStats", 
    "getCompanyStats", 
    "getEpicBattleStats", 
    "getEpicRandomStats", 
    "getFalloutStats", 
    "getFortBattlesInClanStats", 
    "getFortBattlesStats", 
    "getFortSortiesInClanStats", 
    "getFortSortiesStats", 
    "getGlobalMapAbsoluteStats", 
    "getGlobalMapChampionStats", 
    "getGlobalMapMiddleStats", 
    "getGlobalMapStats", 
    "getGlobalStats", 
    "getHistoricalStats", 
    "getPrestigeStats", 
    "getRandomStats", 
    "getRanked10x10Stats", 
    "getRankedStats", 
    "getRated7x7Stats", 
    "getSeasonRanked15x15Stats", 
    "getSeasonRankedStats", 
    "getSeasonRated7x7Stats", 
    "getStatTrackersVehicleStatsBlock", 
    "getTeam7x7Stats", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FalloutVehiclesDossiersCut", 
    "_FalloutVehiclesDossiersCut", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getAvgDamage", 
    "getAvgFrags", 
    "getBattlesStats", 
    "getConsumablesDamageDealt", 
    "getConsumablesFragsCount", 
    "getDamageEfficiency", 
    "getFragsEfficiency", 
    "getMarksOfMastery", 
    "getMaxDamage", 
    "getMaxFrags", 
    "getTotalDamageDelt", 
    "getTotalFragsCount", 
    "getTotalVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.FalloutVehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._FalloutVehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclesDossiersCut(battlesCount, wins, winPoints, xp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesFragsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getDamageEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getFragsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalDamageDelt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalFragsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_STVehStatsDossierCut", 
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._STVehStatsDossierCut

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

STVehStatsDossierCut(frags,)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleSquadBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IS_SOLO", 
    "_PLACES_COUNT", 
    "_RANK_RANGES"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_BattleRoyaleVehicleStats__DAMAGE_DEALT", 
    "_BattleRoyaleVehicleStats__DAMAGE_RECEIVED", 
    "_BattleRoyaleVehicleStats__DIRECT_HITS", 
    "_BattleRoyaleVehicleStats__END_INDEX", 
    "_BattleRoyaleVehicleStats__FRAGS", 
    "_BattleRoyaleVehicleStats__MAX_DAMAGE_DEALT", 
    "_BattleRoyaleVehicleStats__MAX_FRAGS", 
    "_BattleRoyaleVehicleStats__MAX_XP", 
    "_BattleRoyaleVehicleStats__SHOTS", 
    "_BattleRoyaleVehicleStats__SURVIVED_BATTLES", 
    "_BattleRoyaleVehicleStats__XP", 
    "_BattleRoyaleVehicleStats__checkAndInitData", 
    "_getAvgValue", 
    "addDamageDealt", 
    "addDamageReceived", 
    "addDirectHits", 
    "addFrags", 
    "addShots", 
    "addSurvivedBattles", 
    "addXP", 
    "getAchivedLevelSum", 
    "getAverageLevel", 
    "getAveragePosition", 
    "getAvgDamage", 
    "getAvgDamageReceived", 
    "getAvgFrags", 
    "getAvgXP", 
    "getBattlesCount", 
    "getDamageDealt", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDeathsCount", 
    "getFragsCount", 
    "getFragsEfficiency", 
    "getHitsCount", 
    "getHitsEfficiency", 
    "getLossesCount", 
    "getMaxDamage", 
    "getMaxFrags", 
    "getMaxXp", 
    "getPositionSum", 
    "getShotsCount", 
    "getSurvivedBattlesCount", 
    "getWinsCount", 
    "getXP", 
    "incrementLevel", 
    "incrementPlace", 
    "levels", 
    "places", 
    "rawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._BattleRoyaleVehicleStats__checkAndInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._getAvgValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allOccurs, effectiveOccurs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDirectHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addSurvivedBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAchivedLevelSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAverageLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAveragePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDeathsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getLossesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getPositionSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getShotsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getSurvivedBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getWinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.levels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.places

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.rawData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.ClanStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "getBattlesCountBefore8_9", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_9"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore8_9

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore9_0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getXpBefore8_9

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.dossier.stats.ClubMemberDossierStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRated7x7Stats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.ClubMemberDossierStats.getRated7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubMemberDossierStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "getBattlesCountBefore8_9", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_9"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore8_9

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore9_0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getXpBefore8_9

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_getStatsBlock", 
    "getAttackCount", 
    "getCaptureEnemyBuildingTotalCount", 
    "getCombatCount", 
    "getCombatLosses", 
    "getCombatWins", 
    "getCombatWinsEfficiency", 
    "getDefenceCount", 
    "getEnemyBaseCaptureCount", 
    "getEnemyBaseCaptureCountInAttack", 
    "getLossOwnBuildingTotalCount", 
    "getLossesCount", 
    "getOwnBaseLossCount", 
    "getOwnBaseLossCountInDefence", 
    "getProfitFactor", 
    "getResourceCaptureCount", 
    "getResourceLossCount", 
    "getSuccessAttackCount", 
    "getSuccessDefenceCount", 
    "getWinsCount", 
    "getWinsEfficiency"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getAttackCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCaptureEnemyBuildingTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatLosses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getDefenceCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCountInAttack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossOwnBuildingTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCountInDefence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getProfitFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceCaptureCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceLossCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessAttackCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessDefenceCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getStatsBlock", 
    "getAbsoluteBattlesCount", 
    "getAvgLoot", 
    "getChampionBattlesCount", 
    "getLoot", 
    "getLootInAbsolute", 
    "getLootInChampion", 
    "getLootInMiddle", 
    "getMiddleBattlesCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAbsoluteBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAvgLoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getChampionBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInAbsolute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInChampion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInMiddle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getMiddleBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getStatsBlock", 
    "getBattleLifeTime", 
    "getCreationTime", 
    "getLastBattleTime", 
    "getMileage", 
    "getTreesCut"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getBattleLifeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getLastBattleTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getMileage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getTreesCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getAcceptableAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrestigeVehiclesDossiersCut(currentLevel, remainingPoints)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentLevel", 
    "remainingPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrestigeVehiclesDossiersCut object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrestigeVehiclesDossiersCut object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.currentLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.remainingPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.RandomStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore8_8", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_8"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getAcceptableAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore8_8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore9_0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getXpBefore8_8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getSeasonsBlock", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getAcceptableAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getSeasonsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getAcceptableAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.dossier.stats.TankmanDossierStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.TankmanDossierStats.getTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TankmanDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStatsBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getAcceptableAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.TotalStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TotalStatsBlock__accumulateByStatName", 
    "_TotalStatsBlock__getMaxByStatName", 
    "_getAcceptableAchieves", 
    "_getStat", 
    "_getStat2", 
    "_getStatMax", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore8_8", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_8"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__accumulateByStatName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName, statsBlockType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__getMaxByStatName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName, statsBlockType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getAcceptableAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore8_8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore9_0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getXpBefore8_8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.VEHICLE_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "A15x15_CUT", 
    "A30x30_CUT", 
    "A7x7_CUT", 
    "ALL", 
    "COMP7_CUT_ARCHIVE_DRAGON", 
    "COMP7_CUT_ARCHIVE_GRIFFIN", 
    "COMP7_CUT_ARCHIVE_MANTICORE", 
    "COMP7_CUT_ARCHIVE_PEGASUS", 
    "COMP7_CUT_SEASON_1", 
    "COMP7_CUT_SEASON_2", 
    "COMP7_CUT_SEASON_3", 
    "CUSTOMIZATION_ACHIEVEMENTS", 
    "EPIC_BATTLE_CUT", 
    "FALLOUT_CUT", 
    "FORT_BATTLES_CUT", 
    "FORT_SORTIES_CUT", 
    "FRAGS", 
    "GLOBAL_MAP_COMMON_CUT", 
    "HISTORICAL_CUT", 
    "MARK_OF_MASTERY_CUT", 
    "PRESTIGE_SYSTEM", 
    "RANKED_CUT", 
    "RANKED_CUT_10X10", 
    "RANKED_CUT_ARCHIVE", 
    "RANKED_CUT_SEASON_1", 
    "RANKED_CUT_SEASON_2", 
    "RANKED_CUT_SEASON_3", 
    "RATED_7x7_CUT", 
    "STAT_TRACKERS_VEH_STATS_CUT", 
    "VEHICLE_ACHIEVEMENTS"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBlockName", 
    "_getMaxBlockName", 
    "_getVehDossiersCut"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getBlockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getMaxBlockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats._ACTION_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_getStat2", 
    "_getStats2Block", 
    "getArmorUsingEfficiency", 
    "getAvgDamageAssistedStun", 
    "getAvgDamageBlocked", 
    "getAvgStunNumber", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getBattlesCountWithStun", 
    "getDamageAssistedEfficiency", 
    "getDamageAssistedEfficiencyWithStan", 
    "getDamageAssistedRadio", 
    "getDamageAssistedStun", 
    "getDamageAssistedTrack", 
    "getDamageBlockedByArmor", 
    "getHeHits", 
    "getHeHitsReceived", 
    "getNoDamageShotsReceived", 
    "getOriginalXP", 
    "getPierced", 
    "getPiercedReceived", 
    "getPotentialDamageReceived", 
    "getRecord", 
    "getShotsReceived", 
    "getStunNumber"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicle Physics and Movement

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recordName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._CommonStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getBattlesCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._CommonStatsBlock.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.stats._EPIC_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMaxDamageWithAvatar", 
    "getMaxFragsWithAvatar"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxDamageWithAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxFragsWithAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getMaxVictoryPoints"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock.getMaxVictoryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._MaxStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMaxDamage", 
    "getMaxFrags", 
    "getMaxXp"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMaxDamageVehicle", 
    "getMaxFragsVehicle", 
    "getMaxXpVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._NEAREST_ACHIEVEMENTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStatsBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.dossier.stats._StatsBlockAbstract

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAvgValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._StatsBlockAbstract._getAvgValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, allOccursGetter, effectiveOccursGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getTotalRanksCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock.getTotalRanksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.shared.gui_items.dossier.stats._TOP_ACHIEVEMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "VehiclesDossiersCut", 
    "_VehiclesDossiersCut", 
    "_getBattlesStats", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getBattlesStats", 
    "getMarkOfMasteryForVehicle", 
    "getMarksOfMastery", 
    "getVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.VehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._VehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclesDossiersCut(battlesCount, wins, xp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableRange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.dossier.stats._nearestSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.getAchieveSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.stats.getAvailableNationsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.getAvailableVehicleTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.stats.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Maps and Environment

### gui.shared.gui_items.dossier.stats.makeAchievesStorageName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.stats.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.dossier.stats.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.dossier.stats.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.keys (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.pop (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.copy (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.items (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.clear (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.values (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock.getTotalRanksCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock._getSeasonsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountClanStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxFragsWithAvatar (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxDamageWithAvatar (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__getMaxByStatName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__accumulateByStatName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatMax (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInChampion (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAvgLoot (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAbsoluteBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getMiddleBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInMiddle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLoot (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getChampionBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInAbsolute (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleSquadBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._CommonStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._CommonStatsBlock.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlockAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StatsBlockAbstract - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract._getAvgValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> collections (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._FalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock.getMaxVictoryPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getAttackCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceCaptureCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCaptureEnemyBuildingTotalCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCountInAttack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceLossCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatLosses (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossOwnBuildingTotalCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWins (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessDefenceCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessAttackCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getDefenceCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getProfitFactor (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCountInDefence (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.mark_of_mastery (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock.getXpBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.dossier.stats.TankmanDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TankmanDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TankmanDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getXpBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getShotsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addSurvivedBattles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.rawData (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getSurvivedBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getPositionSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addShots (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementLevel (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementPlace (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAverageLevel (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDirectHits (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAveragePosition (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._getAvgValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAchivedLevelSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.places (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._BattleRoyaleVehicleStats__checkAndInitData (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.levels (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxXp (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubMemberDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubMemberDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubMemberDossierStats.getRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._STVehStatsDossierCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountCompanyStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.CompanyStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.FalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalDamageDelt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._FalloutVehiclesDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.FalloutVehiclesDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.RandomStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._VehiclesDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.VehiclesDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.HistoricalStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.currentLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._make (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._replace (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._asdict (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.remainingPoints (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> dossiers2.ui.layouts (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getMileage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getLastBattleTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getBattleLifeTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getTreesCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getCreationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleSoloBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getDrawsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getLossesEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats._MapStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MapStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MapStatsBlock._packMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MapStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MapStatsBlock.getMaps (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MapStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MapStatsBlock._getMapDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MapStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MapStatsBlock.MapDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.Rated7x7Stats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock.getMaxAssisted (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock.getMaxDamageBlockedByArmor (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock.getMaxAssistedVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock.getMaxDamageBlockedByArmorVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._TotalAccountRanked10x10StatsBlock__getSeasonID (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock.getAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getAvgVictoryPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getFlagsAbsorbed (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getVictoryPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getFlagsDelivered (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock.getTotalRanksCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getSeasonsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock.getProduction (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock.getCreationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.hasAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.getAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.TotalStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock.getVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.RankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.hasAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.getStepsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock._getSeasonsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.defaultdict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.defaultdict.copy (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock._StoredRankedSeasonsStatsBlock__getTotalStatistics (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock._StoredRankedSeasonsStatsBlock__getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getSeasonsStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.hadAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getSeasonStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock.hasAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock.getCreationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock.getLastBattleTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._MapStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getLostVehiclesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getKilledVehiclesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getBattlesCountInDefence (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDefenceDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getAttackDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getBattlesCountInAttack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealtInAttack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getKilledLostVehiclesRatio (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats._getMapDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealtInDefence (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats._packMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDroppedCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubTotalStats._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxXpVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getShotsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getLossesEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAchivedLevelSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getSurvivedBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getHitsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__getSumByVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getPositionSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAverageLevel (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__getAvgValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDrawsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxDamageVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAveragePosition (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__initVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getHitsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.placesCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxXp (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getPlaceData (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getSurvivalEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.isSolo (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxFragsVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._DossierStats - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._DossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._DossierStats._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._DossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._DossierStats._getDossierDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory - **INHERITS** -> gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.ClubDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.ClubDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsBlock.getRecord (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsBlock._getStat (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon - **INHERITS** -> gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.GlobalMapCommon._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.range - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.range.count (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.range - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.range.index (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.range.stop (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.range.start (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.stats.range.step (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.range - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock._getStatMax (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock.getRecord (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock.isAchievementInLayout (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock.getSignificantAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock.getAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock._AchievementsBlock__isAchieveValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock.getAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock.getNearestAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock.getTopAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats._AchievementsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortDossierStats.getSortiesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortDossierStats - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.stats.FortDossierStats.getBattlesStats (Runtime class dictionary)