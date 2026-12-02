# comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos
- **Objects:** 35
- **Updated:** 2026-12-02 10:58:02

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "COMP7_STATISTICS_LAYOUT", 
    "PROFILE", 
    "PROFILE_DROPDOWN_KEYS", 
    "PUtils", 
    "ProfileComp7StatisticsVO", 
    "ProfileDictStatisticsVO", 
    "R", 
    "absolute_import", 
    "backport", 
    "formatChartsData", 
    "getComp7StatisticsVO", 
    "getDetailedStatisticsData", 
    "getVehStatsByNation", 
    "getVehStatsByTypes", 
    "packAvgDmgLditItemData"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 697, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_HITS", 
    "PROFILE_PARAMS_TOOLTIP_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_KDR", 
    "PROFILE_PARAMS_TOOLTIP_KDR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_KDR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS_BODY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bodyParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (coeff2, valueReceiveFunction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, description, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, getValueMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.R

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

**Additional Topics:** User Interface, XML and Game Configuration

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.formatChartsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getComp7StatisticsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getDetailedStatisticsData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByNation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesStats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesStats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.packAvgDmgLditItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avgDmg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderText (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getDetailedData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable (Runtime class dictionary)