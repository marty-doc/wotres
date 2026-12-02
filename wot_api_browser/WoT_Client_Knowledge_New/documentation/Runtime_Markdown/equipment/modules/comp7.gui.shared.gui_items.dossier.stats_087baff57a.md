# comp7.gui.shared.gui_items.dossier.stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.shared.gui_items.dossier.stats
- **Objects:** 157
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.gui.shared.gui_items.dossier.stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/shared/gui_items/dossier/stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AccountComp7StatsBlock", 
    "AccountDossierStats", 
    "Comp7StatsBlock", 
    "Comp7VehiclesDossiersCut", 
    "VehicleDossierStats", 
    "_Battle2StatsBlock", 
    "_BattleStatsBlock", 
    "_Comp7VehiclesDossiersCut", 
    "_MaxStatsBlock", 
    "_MaxVehicleStatsBlock", 
    "_VehiclesStatsBlock", 
    "_logger", 
    "absolute_import", 
    "getComp7DossierStats", 
    "logging", 
    "math", 
    "namedtuple", 
    "round_py2_style_int", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMaxEquipmentDamageDealtVehicle", 
    "getMaxHealthRepairVehicle", 
    "getMaxPrestigePointsVehicle"
  ], 
  "bases": [
    "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxEquipmentDamageDealtVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxHealthRepairVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxPrestigePointsVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats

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

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Clans and Team Play, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Clans and Team Play, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_getDossierBlock", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getAvgHealthRepair", 
    "getAvgPoiCaptured", 
    "getAvgPrestigePoints", 
    "getAvgRoleSkillUsed", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getHealthRepair", 
    "getMaxEquipmentDamageDealt", 
    "getMaxHealthRepair", 
    "getMaxPrestigePoints", 
    "getMaxSquadWinSeries", 
    "getMaxWinSeries", 
    "getPoiCaptured", 
    "getPrestigePoints", 
    "getRoleSkillUsed", 
    "getSuperSquadBattlesCount", 
    "getSuperSquadWins"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getDossierBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier, blockPrefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsMaxBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgHealthRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPoiCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPrestigePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgRoleSkillUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getHealthRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxEquipmentDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxHealthRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxPrestigePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxSquadWinSeries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxWinSeries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPoiCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPrestigePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getRoleSkillUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut"
  ]
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_VehicleDossierStats__itemsCache", 
    "getBattleRoyaleSoloStats", 
    "getBattleRoyaleSquadStats", 
    "getClanStats", 
    "getCompanyStats", 
    "getEpicBattleStats", 
    "getEpicRandomStats", 
    "getFalloutStats", 
    "getFortBattlesStats", 
    "getFortSortiesStats", 
    "getGlobalMapStats", 
    "getGlobalStats", 
    "getHistoricalStats", 
    "getRandomStats", 
    "getRanked10x10Stats", 
    "getRankedStats", 
    "getRated7x7Stats", 
    "getTeam7x7Stats", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock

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

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicle Physics and Movement

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recordName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getAvgDamage", 
    "getAvgDamageReceived", 
    "getAvgEnemiesSpotted", 
    "getAvgFrags", 
    "getAvgXP", 
    "getCapturePoints", 
    "getDamageDealt", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDeathsCount", 
    "getDroppedCapturePoints", 
    "getFrags8p", 
    "getFragsCount", 
    "getFragsEfficiency", 
    "getHitsCount", 
    "getHitsEfficiency", 
    "getShotsCount", 
    "getSpottedEnemiesCount", 
    "getSurvivalEfficiency", 
    "getSurvivedBattlesCount", 
    "getWinAndSurvived", 
    "getXP"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Detection and Visibility, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, Detection and Visibility, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Comp7VehiclesDossiersCut(battlesCount, wins, xp, prestigePoints)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battlesCount", 
    "prestigePoints", 
    "wins", 
    "xp"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Comp7VehiclesDossiersCut object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Comp7VehiclesDossiersCut object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.prestigePoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.wins

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.xp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock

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

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock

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

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock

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

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.VehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._VehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclesDossiersCut(battlesCount, wins, xp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableRange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.shared.gui_items.dossier.stats._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7.gui.shared.gui_items.dossier.stats.getComp7DossierStats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.shared.gui_items.dossier.stats.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

## Relationships

- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._VehiclesDossiersCut (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.VehiclesDossiersCut (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPoiCaptured (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPrestigePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxPrestigePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxWinSeries (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsMaxBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPoiCaptured (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getRoleSkillUsed (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxHealthRepair (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadWins (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getDossierBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxSquadWinSeries (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getHealthRepair (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadBattlesCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxEquipmentDamageDealt (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgRoleSkillUsed (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgHealthRepair (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPrestigePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStats2Block (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **INHERITS** -> gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **INHERITS** -> comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._packVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxHealthRepairVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxEquipmentDamageDealtVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxPrestigePointsVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut - **INHERITS** -> comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._make (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._replace (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_PROPERTY** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.battlesCount (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_METHOD** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._asdict (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_PROPERTY** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.xp (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_PROPERTY** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.prestigePoints (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut - **DECLARES_PROPERTY** -> comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.wins (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.shared.gui_items.dossier.stats - **IMPORTS** -> math (Runtime module namespace reference)