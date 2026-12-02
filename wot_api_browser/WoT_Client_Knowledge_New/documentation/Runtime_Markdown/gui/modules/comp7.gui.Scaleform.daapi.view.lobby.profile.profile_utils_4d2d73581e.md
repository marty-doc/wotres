# comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils
- **Objects:** 51
- **Updated:** 2026-12-02 10:58:02

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AVERAGE_SECTION_COMP7_FIELDS", 
    "AVERAGE_SECTION_COMP7_VEHICLE_FIELDS", 
    "COMMON_SECTION_COMP7_FIELDS", 
    "COMMON_SECTION_COMP7_VEHICLE_FIELDS", 
    "COMP7_STATISTICS_LAYOUT", 
    "COMP7_VEHICLE_STATISTICS_LAYOUT", 
    "DetailedStatisticsUtils", 
    "PROFILE", 
    "ProfileUtils", 
    "RECORD_SECTION_COMP7_FIELDS", 
    "RECORD_SECTION_COMP7_VEHICLE_FIELDS", 
    "_AvgAssistedStunDmgComp7Field", 
    "_AvgPoiCapturedField", 
    "_AvgPrestigePointsField", 
    "_AvgRoleSkillUsedField", 
    "_MaxEquipmentDamageDealtField", 
    "_MaxHealthRepairField", 
    "_MaxPrestigePointsField", 
    "_MaxWinSeriesField", 
    "_PoiCapturedField", 
    "_avgAssignedDmgComp7Field", 
    "absolute_import", 
    "backport", 
    "commonProfileUtils"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDetailedDataObject", 
    "getStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getDetailedDataObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils"
}

**Additional Topics:** Statistics and Analytics

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils"
}

**Additional Topics:** Statistics and Analytics

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE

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

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.get_ranked_season_lbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.profile_dropdown_labels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils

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

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.createToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bodyParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (coeff2, valueReceiveFunction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatFloatPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvailableValueStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvgDamageBlockedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getFormattedWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelViewTypeDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getRecordTooltipDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getTotalBattlesHeaderParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, description, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getValueOrUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getVehicleRecordTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, getValueMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packLditItemData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileDossierInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getOtherStrings", 
    "_getSelfStrings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getOtherStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getSelfStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MaxEquipmentDamageDealtField__getVehicle", 
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._MaxEquipmentDamageDealtField__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MaxHealthRepairField__getVehicle", 
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._MaxHealthRepairField__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MaxPrestigePointsField__getVehicle", 
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._MaxPrestigePointsField__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._avgAssignedDmgComp7Field

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getIconPath (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.createToolTipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packLditItemData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._MaxEquipmentDamageDealtField__getVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getSelfStrings (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getOtherStrings (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getDetailedDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._MaxHealthRepairField__getVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._MaxPrestigePointsField__getVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildTooltipData (Runtime class dictionary)