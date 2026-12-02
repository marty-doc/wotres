# gui.battle_results.components.vehicles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.components.vehicles
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:31

## Objects

### gui.battle_results.components.vehicles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/vehicles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "AllEpicVehicleStatValuesBlock", 
    "AllRegularVehicleStatValuesBlock", 
    "AllStrongholdVehicleStatValuesBlock", 
    "AvatarInfo", 
    "BATTLE_RESULTS", 
    "BadgeBlock", 
    "DEATH_REASON_ALIVE", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicTeamStatsBlock", 
    "EpicVehicleStatValuesBlock", 
    "EpicVehicleStatsBlock", 
    "ICONS_SIZES", 
    "ILobbyContext", 
    "ISettingsCore", 
    "NO_OWNER_DEATH_REASON_IDS", 
    "PersonalVehiclesEpicStatsBlock", 
    "PersonalVehiclesRankedStatsBlock", 
    "PersonalVehiclesRegularStatsBlock", 
    "PersonalVehiclesStrongholdStatsBlock", 
    "PropertyValue", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RES_ICONS", 
    "RankedResultsListItemStatsBlock", 
    "RankedResultsTeamDataStatsBlock", 
    "RankedResultsTeamPartDataStatsBlock", 
    "RankedResultsTeamStatsBlock", 
    "RankedVehicleStatValuesBlock", 
    "RegularTeamStatsBlock", 
    "RegularVehicleStatValuesBlock", 
    "RegularVehicleStatsBlock", 
    "StrongholdTeamStatsBlock", 
    "StrongholdVehicleStatValuesBlock", 
    "StrongholdVehicleStatsBlock", 
    "TeamPlayerNameBlock", 
    "TeamStatsBlock", 
    "TwoTeamsStatsBlock", 
    "USER_TAG", 
    "_STAT_STUN_FIELD_NAMES", 
    "_STAT_VALUES_VO_REPLACER", 
    "_getStunFilter", 
    "backport", 
    "base", 
    "dependency", 
    "fillKillerInfoBlock", 
    "getIconPath", 
    "getSmallIconPath", 
    "i18n", 
    "ranked", 
    "shared", 
    "sort_keys", 
    "style", 
    "text_styles"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 529, 
  "attribute_names": [
    "ALLVEHICLES", 
    "BATTLERATING_TOOLTIP_BETTER_BODY", 
    "BATTLERATING_TOOLTIP_BETTER_HEADER", 
    "BATTLERATING_TOOLTIP_USUAL_BODY", 
    "BATTLERATING_TOOLTIP_USUAL_HEADER", 
    "BATTLERATING_TOOLTIP_WORSE_BODY", 
    "BATTLERATING_TOOLTIP_WORSE_HEADER", 
    "BATTLERESULT_BATTLERATING_BETTER_HEADER", 
    "BATTLERESULT_BATTLERATING_NONE_HEADER", 
    "BATTLERESULT_BATTLERATING_USUAL_HEADER", 
    "BATTLERESULT_BATTLERATING_WORSE_HEADER", 
    "BATTLERESULT_COMP7LIGHT_TEAM_PRESTIGEPOINTS_BODY", 
    "BATTLERESULT_COMP7LIGHT_TEAM_PRESTIGEPOINTS_HEADER", 
    "BATTLERESULT_NAVIGATION_BATTLERESULTS", 
    "BATTLERESULT_NAVIGATION_FINANCIALREPORT", 
    "BATTLERESULT_NAVIGATION_MISSIONSPROGRESS", 
    "BATTLERESULT_NAVIGATION_TEAMEFFICIENCY", 
    "BATTLERESULT_TEAM_PRESTIGEPOINTS_BODY", 
    "BATTLERESULT_TEAM_PRESTIGEPOINTS_HEADER", 
    "COMMON_ARENA_FULLNAME", 
    "COMMON_ARENA_NAMEANDMODE", 
    "COMMON_BATTLEEFFICIENCYWITHOUTOREDERS_TITLE", 
    "COMMON_BATTLEEFFICIENCYWITHSKILLS_TITLE", 
    "COMMON_BATTLEEFFICIENCY_ALLIES", 
    "COMMON_BATTLEEFFICIENCY_ALLYBASE", 
    "COMMON_BATTLEEFFICIENCY_BASECAPTURE", 
    "COMMON_BATTLEEFFICIENCY_BASES", 
    "COMMON_BATTLEEFFICIENCY_ENEMYBASE", 
    "COMMON_BATTLEEFFICIENCY_NEUTRALBASE", 
    "COMMON_BATTLEEFFICIENCY_NOEFFICIENCY", 
    "COMMON_BATTLEEFFICIENCY_NONE", 
    "COMMON_BATTLEEFFICIENCY_TECHNIQUE", 
    "COMMON_BATTLEEFFICIENCY_TITLE", 
    "COMMON_BATTLEEFFICIENCY_UPPERCASED_TITLE", 
    "COMMON_BATTLETYPE_SORTIE", 
    "COMMON_CLANABBREV", 
    "COMMON_CREWMEMBER_DESCRIPTION", 
    "COMMON_CREWMEMBER_NEWSKILL", 
    "COMMON_DETAILS_BUYPREMIUMBTN", 
    "COMMON_DETAILS_CREDITSTITLE", 
    "COMMON_DETAILS_CRYSTAL", 
    "COMMON_DETAILS_GETPREMBTN", 
    "COMMON_DETAILS_NOPREMTITLE", 
    "COMMON_DETAILS_PREMIUMADVERTISING_BONUS", 
    "COMMON_DETAILS_PREMIUMADVERTISING_CREDITS", 
    "COMMON_DETAILS_PREMIUMPLUS_BONUS", 
    "COMMON_DETAILS_PREMIUMPLUS_CREDITS", 
    "COMMON_DETAILS_PREMIUMPLUS_PREMIUM", 
    "COMMON_DETAILS_PREMIUMPLUS_QUESTS", 
    "COMMON_DETAILS_PREMIUMPLUS_SQUAD", 
    "COMMON_DETAILS_PREMTITLE", 
    "COMMON_DETAILS_XPTITLE", 
    "COMMON_DETAILS_XPTITLESQUAD", 
    "COMMON_FITTING_PURCHASE", 
    "COMMON_FITTING_RESEARCH", 
    "COMMON_MAINFINISHREASONTITLE", 
    "COMMON_MISSIONS_NOPROGRESS_BUTTON", 
    "COMMON_MISSIONS_NOPROGRESS_DESCRIPTION", 
    "COMMON_MISSIONS_NOPROGRESS_HEADER", 
    "COMMON_NEWSKILLPREDICTION", 
    "COMMON_NOINCOME_ALERT_TEXT", 
    "COMMON_NOINCOME_ALERT_TITLE", 
    "COMMON_NOPROGRESS", 
    "COMMON_OVERTIMEFINISHREASONTITLE", 
    "COMMON_PLAYER_NAMEWITHCLAN", 
    "COMMON_PLUSBONUS_BONUSLEFTADDITIONALTEXT", 
    "COMMON_PLUSBONUS_EARNEDMESSAGE", 
    "COMMON_PLUSBONUS_EARNINGSINFORMATION", 
    "COMMON_PLUSBONUS_PREMIUMPLUSADD", 
    "COMMON_PLUSBONUS_WOTPLUS", 
    "COMMON_PLUSBONUS_WOTPREMIUM", 
    "COMMON_PLUSBONUS_YOUROCK", 
    "COMMON_PREMIUMBONUS", 
    "COMMON_PREMIUMBONUS_APPLIEDBONUS", 
    "COMMON_PREMIUMBONUS_APPLYBONUSBTN", 
    "COMMON_PREMIUMBONUS_BONUSLEFT", 
    "COMMON_PREMIUMBONUS_BONUSMULTIPLIER", 
    "COMMON_PREMIUMBONUS_DESCRIPTION", 
    "COMMON_PREMIUMBONUS_EARNMORE", 
    "COMMON_PREMIUMBONUS_EXPIREDBATTLERESULT", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENDISABLED", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENDISABLEDWITHINFO", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENENABLED", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENENABLEDWITHINFO", 
    "COMMON_PREMIUMBONUS_RULE", 
    "COMMON_PREMIUMBONUS_TANKMENSTATECHANGED", 
    "COMMON_PREMIUMBONUS_TANKMENSTATECHANGEDWITHINFO", 
    "COMMON_PREMIUMBONUS_TANKSTATECHANGED", 
    "COMMON_PREMIUMBONUS_TANKSTATECHANGEDWITHINFO", 
    "COMMON_PREMIUMBONUS_UNAVAILABLE", 
    "COMMON_PROGRESSTITLE", 
    "COMMON_QUESTS_NOPROGRESS", 
    "COMMON_RESEARCHPREDICTION", 
    "COMMON_RESULTSSHAREBTN", 
    "COMMON_STARTTIME", 
    "COMMON_TOOLTIP_ARMOR_DESCRIPTION", 
    "COMMON_TOOLTIP_ARMOR_HEADER", 
    "COMMON_TOOLTIP_ARMOR_PART1", 
    "COMMON_TOOLTIP_ARMOR_PART2", 
    "COMMON_TOOLTIP_ARMOR_PART3", 
    "COMMON_TOOLTIP_ASSIST_DESCRIPTION", 
    "COMMON_TOOLTIP_ASSIST_HEADER", 
    "COMMON_TOOLTIP_ASSIST_PART1", 
    "COMMON_TOOLTIP_ASSIST_PART2", 
    "COMMON_TOOLTIP_ASSIST_TOTAL", 
    "COMMON_TOOLTIP_CAPTURE_DESCRIPTION", 
    "COMMON_TOOLTIP_CAPTURE_HEADER", 
    "COMMON_TOOLTIP_CAPTURE_TOTALPOINTS", 
    "COMMON_TOOLTIP_COUNTER", 
    "COMMON_TOOLTIP_COUNTER_FORENEMY", 
    "COMMON_TOOLTIP_COUNTER_NOITEMS", 
    "COMMON_TOOLTIP_CRITS_CRITDAMAGE", 
    "COMMON_TOOLTIP_CRITS_CRITDESTRUCTION", 
    "COMMON_TOOLTIP_CRITS_CRITWOUND", 
    "COMMON_TOOLTIP_CRITS_DESCRIPTION", 
    "COMMON_TOOLTIP_CRITS_HEADER", 
    "COMMON_TOOLTIP_CRITS_TOTAL", 
    "COMMON_TOOLTIP_DAMAGE_DESCRIPTION", 
    "COMMON_TOOLTIP_DAMAGE_HEADER", 
    "COMMON_TOOLTIP_DAMAGE_PART1", 
    "COMMON_TOOLTIP_DAMAGE_PART2", 
    "COMMON_TOOLTIP_DEFENCE_DESCRIPTION", 
    "COMMON_TOOLTIP_DEFENCE_HEADER", 
    "COMMON_TOOLTIP_DEFENCE_TOTALPOINTS", 
    "COMMON_TOOLTIP_KILL0_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL1_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL2_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL3_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL4_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL5_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL6_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL7_DESCRIPTION", 
    "COMMON_TOOLTIP_KILLCOMMON_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL_HEADER", 
    "COMMON_TOOLTIP_PARAMS_VAL", 
    "COMMON_TOOLTIP_PARAMS_VAL_SECONDS", 
    "COMMON_TOOLTIP_SPOTTED_DESCRIPTION", 
    "COMMON_TOOLTIP_SPOTTED_HEADER", 
    "COMMON_TOOLTIP_STUN_DESCRIPTION", 
    "COMMON_TOOLTIP_STUN_HEADER", 
    "COMMON_TOOLTIP_STUN_PART1", 
    "COMMON_TOOLTIP_STUN_PART2", 
    "COMMON_TOOLTIP_STUN_PART3", 
    "COMMON_TOOLTIP_TEAMKILL0_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL1_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL2_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL3_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL4_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL5_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL_1_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL_HEADER", 
    "COMMON_TOOLTIP_XPTITLESQUAD", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART1", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART2", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART3", 
    "COMMON_TOTALTOOLTIP_ASSIST_PART1", 
    "COMMON_TOTALTOOLTIP_ASSIST_PART2", 
    "COMMON_TOTALTOOLTIP_ASSIST_TOTAL", 
    "COMMON_TOTALTOOLTIP_DAMAGE_PART1", 
    "COMMON_TOTALTOOLTIP_DAMAGE_PART2", 
    "COMMON_TOTALTOOLTIP_STUN_PART1", 
    "COMMON_TOTALTOOLTIP_STUN_PART2", 
    "COMMON_TOTALTOOLTIP_STUN_PART3", 
    "COMMON_VEHICLESTATE_ALIVE", 
    "COMMON_VEHICLESTATE_DEAD0", 
    "COMMON_VEHICLESTATE_DEAD0_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD0_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD1", 
    "COMMON_VEHICLESTATE_DEAD12", 
    "COMMON_VEHICLESTATE_DEAD13", 
    "COMMON_VEHICLESTATE_DEAD1_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD1_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD2", 
    "COMMON_VEHICLESTATE_DEAD27", 
    "COMMON_VEHICLESTATE_DEAD29", 
    "COMMON_VEHICLESTATE_DEAD2_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD2_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD3", 
    "COMMON_VEHICLESTATE_DEAD30", 
    "COMMON_VEHICLESTATE_DEAD30_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD30_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD35", 
    "COMMON_VEHICLESTATE_DEAD3_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD3_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD4", 
    "COMMON_VEHICLESTATE_DEAD5", 
    "COMMON_VEHICLESTATE_DEAD5_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD5_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD6", 
    "COMMON_VEHICLESTATE_DEAD7", 
    "COMMON_VEHICLESTATE_DEAD7_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD7_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD_ENUM", 
    "COMMON_VEHICLESTATE_PREMATURELEAVE", 
    "COMMON_VEHICLESTATE_VICTORY", 
    "COMMON_VEHICLE_DETAILS", 
    "COMMON_VEHICLE_PURCHASE", 
    "COMMON_VEHICLE_RESEARCH", 
    "COMMON_WOTPLUSBONUS_BONUSLEFT", 
    "COMMON_XPMULTIPLIERSIGN", 
    "COMMS_LIKES_PBS_TEXT_01", 
    "COMMS_LIKES_PBS_TOOLTIP_BODY", 
    "COMMS_LIKES_PBS_TOOLTIP_BODYSINGLE", 
    "COMMS_LIKES_PBS_TOOLTIP_HEADER", 
    "CONDITIONS_TYPE_AND", 
    "CONDITIONS_TYPE_OR", 
    "CUSTOMIZATIONPROGRESS_AWARD_NEWLEVEL", 
    "CUSTOMIZATIONPROGRESS_AWARD_RECEIVED", 
    "CUSTOMIZATIONPROGRESS_DESCR", 
    "CYBERSPORT_BTNTOTEAMPROFILE", 
    "CYBERSPORT_POINTS", 
    "CYBERSPORT_STATUS_LOSE", 
    "CYBERSPORT_STATUS_TIE", 
    "CYBERSPORT_STATUS_WIN", 
    "DETAILS_CALCULATIONS_ADDITIONALBONUS", 
    "DETAILS_CALCULATIONS_AOGASFACTOR", 
    "DETAILS_CALCULATIONS_AUTOBOOSTERS", 
    "DETAILS_CALCULATIONS_AUTOEQUIP", 
    "DETAILS_CALCULATIONS_AUTOLOAD", 
    "DETAILS_CALCULATIONS_AUTOREPAIR", 
    "DETAILS_CALCULATIONS_AUTORESUPPLY", 
    "DETAILS_CALCULATIONS_BASE", 
    "DETAILS_CALCULATIONS_BATTLEPAYMENTS", 
    "DETAILS_CALCULATIONS_BOOSTERS", 
    "DETAILS_CALCULATIONS_CRYSTAL_EVENTS", 
    "DETAILS_CALCULATIONS_CRYSTAL_TOTAL", 
    "DETAILS_CALCULATIONS_ENUM", 
    "DETAILS_CALCULATIONS_EVENT", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_AFK", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_COMP7_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_COMP7_LIGHT_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_EPIC_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_EVENT_AFK", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_EVENT_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_SUICIDE", 
    "DETAILS_CALCULATIONS_FIRSTWIN", 
    "DETAILS_CALCULATIONS_FORTORDER", 
    "DETAILS_CALCULATIONS_FRIENDLYFIRECOMPENSATION", 
    "DETAILS_CALCULATIONS_FRIENDLYFIREPENALTY", 
    "DETAILS_CALCULATIONS_FRIENDLYFIRERANKEDXPPENALTY", 
    "DETAILS_CALCULATIONS_HEAVYTRUCKS", 
    "DETAILS_CALCULATIONS_IGRBONUS", 
    "DETAILS_CALCULATIONS_IGRBONUS_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_INTERMEDIATETOTAL", 
    "DETAILS_CALCULATIONS_MANAGEABLEXPBONUS", 
    "DETAILS_CALCULATIONS_MAXIMUM", 
    "DETAILS_CALCULATIONS_MILITARYMANEUVERS", 
    "DETAILS_CALCULATIONS_MULTIPLIERINFO_BODY", 
    "DETAILS_CALCULATIONS_MULTIPLIERINFO_HEADER", 
    "DETAILS_CALCULATIONS_MULTIPLIERINFO_VEHICLESEPARATOR", 
    "DETAILS_CALCULATIONS_NOPENALTY", 
    "DETAILS_CALCULATIONS_PETCREDITS_FULLLABEL", 
    "DETAILS_CALCULATIONS_PETCREDITS_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_PETXP_FULLLABEL", 
    "DETAILS_CALCULATIONS_PETXP_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_PIGGYBANKINFO", 
    "DETAILS_CALCULATIONS_PLAYERRANKXP", 
    "DETAILS_CALCULATIONS_PREMIUMVEHICLEXP", 
    "DETAILS_CALCULATIONS_REFERRALBONUS", 
    "DETAILS_CALCULATIONS_REFERRALBONUS_FULLLABEL", 
    "DETAILS_CALCULATIONS_REFERRALBONUS_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_SQUADBONUS", 
    "DETAILS_CALCULATIONS_SQUADXP", 
    "DETAILS_CALCULATIONS_SQUADXPPENALTY", 
    "DETAILS_CALCULATIONS_SQUAD_RESTRICTIONS_TITLE", 
    "DETAILS_CALCULATIONS_TACTICALTRAINING", 
    "DETAILS_CALCULATIONS_TITLE_BASE", 
    "DETAILS_CALCULATIONS_TITLE_EXPENSES", 
    "DETAILS_CALCULATIONS_TITLE_TOTAL", 
    "DETAILS_CALCULATIONS_TOTAL", 
    "DETAILS_CALCULATIONS_WOTPLUS", 
    "DETAILS_CALCULATIONS_WOTPLUSBONUS", 
    "DETAILS_CALCULATIONS_WOTPLUSPROBOOST", 
    "DETAILS_CALCULATIONS_XPRECORD", 
    "DETAILS_CALCULATIONS_XPRECORDSIMPLE", 
    "DETAILS_CREDITS", 
    "DETAILS_CRYSTAL", 
    "DETAILS_NOPREM", 
    "DETAILS_PREM", 
    "DETAILS_PREMPLUS", 
    "DETAILS_RESOURCE", 
    "DETAILS_STATS", 
    "DETAILS_TIME", 
    "DETAILS_TIME_EPIC", 
    "DETAILS_TIME_LBL_ARENACREATETIMEONLYSTR", 
    "DETAILS_TIME_LBL_BASESCAPTURED", 
    "DETAILS_TIME_LBL_DURATION", 
    "DETAILS_TIME_LBL_ENUM", 
    "DETAILS_TIME_LBL_OBJECTIVESDESTROYED", 
    "DETAILS_TIME_LBL_OBJECTIVESREACHED", 
    "DETAILS_TIME_LBL_PLAYERKILLED", 
    "DETAILS_TIME_VALUE", 
    "DETAILS_TIME_VAL_NO", 
    "DETAILS_TIME_VAL_YES", 
    "DETAILS_XP", 
    "DETAILS_XP_ABBR", 
    "EXTERMINATIONVICTORY_ALLIES", 
    "EXTERMINATIONVICTORY_ENEMIES", 
    "FALLOUT_CLASSIC_LOSE_CAP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsCalculation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsTimeLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getVehicleDeadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, intType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "content", 
    "icon", 
    "isAtlasSource", 
    "isDynamic", 
    "setRecord", 
    "sizeContent"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock.isAtlasSource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock.isDynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.BadgeBlock.sizeContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_EpicVehicleStatsBlock__allAdded", 
    "_processVehicles", 
    "_setVehicleInfo", 
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "getVO", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.fortResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonalSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.ILobbyContext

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.vehicles.ISettingsCore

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

### gui.battle_results.components.vehicles.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock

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

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.PropertyValue

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PropertyValue(record, reusable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "record", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PropertyValue._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PropertyValue._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PropertyValue object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PropertyValue._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PropertyValue object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PropertyValue.record

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.PropertyValue.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.R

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

### gui.battle_results.components.vehicles.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.vehicles.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.vehicles.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.vehicles.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.vehicles.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.battle_results.components.vehicles.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.vehicles.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.vehicles.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.vehicles.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.vehicles.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.vehicles.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.vehicles.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

### gui.battle_results.components.vehicles.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fakeName", 
    "fakeNameHuge", 
    "nickName", 
    "nickNameHuge", 
    "points", 
    "pointsHuge", 
    "selected", 
    "setRecord", 
    "settingsCore", 
    "standoff", 
    "tags"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeNameHuge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickNameHuge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.points

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.pointsHuge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.selected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.standoff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankedResultsTeamDataStatsBlock__createListsAndSteps", 
    "_RankedResultsTeamDataStatsBlock__fillIncompleteTeam", 
    "_RankedResultsTeamDataStatsBlock__getIsWinTeam", 
    "_RankedResultsTeamDataStatsBlock__getPlayerListIndex", 
    "setRecord", 
    "teamList", 
    "title", 
    "titleAlpha"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__createListsAndSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (listsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__fillIncompleteTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (membersCount, maxCount, lists, listsSteps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getIsWinTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTeam, playerTeam, winTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getPlayerListIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (playerIndex, listsSteps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.teamList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.titleAlpha

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "appendPlayer", 
    "backgroundBlink", 
    "backgroundType", 
    "capacity", 
    "getListCapacity", 
    "getPlayersNumber", 
    "icon", 
    "iconType", 
    "isColorBlind", 
    "isTopList", 
    "listData", 
    "setListBlink", 
    "setListResources", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.appendPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundBlink

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.capacity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getListCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getPlayersNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.iconType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isColorBlind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isTopList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.listData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListBlink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.BiDiStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "hits", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Battle Modes and Scenarios, Damage and Destruction

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damagedKilled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.hits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Damage and Destruction

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Detection and Visibility, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.teamHitsDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAssist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAttack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpOther

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RegularTeamStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_isObserver", 
    "_processVehicles", 
    "_setAchievements", 
    "_setBadge", 
    "_setPlayerInfo", 
    "_setTotalStats", 
    "_setVehicleInfo", 
    "_setVehicleState", 
    "_setVehiclesStats", 
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._processVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, noPenalties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievementsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.badge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.fortResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.hasSelectedBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonalSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPrematureLeave

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rankIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.realKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.squadIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.statValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeStripIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleShortName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleSort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStatePrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStateSuffix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xpSort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.StrongholdTeamStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "hits", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.artilleryFortEquipDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damagedKilled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Visual Effects, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Visual Effects, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.hits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Detection and Visibility, Entities and Components

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.teamHitsDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Damage and Destruction, Entities and Components

### gui.battle_results.components.vehicles.TeamPlayerNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clanLabel", 
    "fakeNameLabel", 
    "fullNameLabel", 
    "igrType", 
    "realNameLabel", 
    "regionLabel", 
    "setPlayerInfo", 
    "setRecord", 
    "tags"
  ], 
  "bases": [
    "gui.battle_results.components.shared.PlayerNameBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.clanLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.fakeNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.fullNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.igrType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.realNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.regionLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TwoTeamsStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addComponent", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.BiDiStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TwoTeamsStatsBlock.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.TwoTeamsStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.TwoTeamsStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.TwoTeamsStatsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.vehicles.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.vehicles.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles._getStunFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.fillKillerInfoBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleStateBlock, deathReason, killerID, reusable, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.vehicles.getSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

## Relationships

- gui.battle_results.components.vehicles.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getResource (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.hits (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.mileage (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.vehicles.PropertyValue - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PropertyValue._replace (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PropertyValue._make (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.PropertyValue.record (Runtime property descriptor)
- gui.battle_results.components.vehicles.PropertyValue - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PropertyValue._asdict (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.PropertyValue.reusable (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **INHERITS** -> gui.battle_results.components.shared.PlayerNameBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.tags (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.realNameLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.setPlayerInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.igrType (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.fakeNameLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.clanLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.fullNameLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.regionLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.TeamPlayerNameBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.vehicles.BadgeBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.BadgeBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.BadgeBlock.content (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.BadgeBlock.isAtlasSource (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.BadgeBlock.sizeContent (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.BadgeBlock.isDynamic (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.BadgeBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.BadgeBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.BadgeBlock.icon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setAchievements (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleState (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._processVehicles (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rank (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.statValues (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setTotalStats (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.intCD (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rankIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.player (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonal (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievements (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.kills (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.fortResource (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.realKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setPlayerInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehiclesStats (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setBadge (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.tkills (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicles (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.squadIndex (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.respawns (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xpSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.USER_TAG - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.mileage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAttack (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.hits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAssist (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpOther (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularTeamStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.StrongholdTeamStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.iconType (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.appendPlayer (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.capacity (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundBlink (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.listData (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListBlink (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getListCapacity (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isTopList (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getPlayersNumber (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundType (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListResources (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isColorBlind (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.icon (Runtime property descriptor)
- gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.init (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ISettingsCore.options (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.battle_results.components.shared (Runtime module namespace reference)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeNameHuge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.tags (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.pointsHuge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.selected (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.points (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickNameHuge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.standoff (Runtime property descriptor)
- gui.battle_results.components.vehicles.TwoTeamsStatsBlock - **INHERITS** -> gui.battle_results.components.shared.BiDiStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.TwoTeamsStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.TwoTeamsStatsBlock.addComponent (Runtime class dictionary)
- gui.battle_results.components.vehicles.TwoTeamsStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.TwoTeamsStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.titleAlpha (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__createListsAndSteps (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getIsWinTeam (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.title (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getPlayerListIndex (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.teamList (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__fillIncompleteTeam (Runtime class dictionary)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock - **INHERITS** -> gui.battle_results.components.shared.BiDiStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.components.vehicles.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievements (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.fortResource (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock._processVehicles (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.rank (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.statValues (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.realKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock._setVehicleInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.respawns (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.kills (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.intCD (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.playerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.xpSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicles (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonal (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.playerRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.rankIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.player (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.squadIndex (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.tkills (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicTeamStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.battle_results.components.ranked (Runtime module namespace reference)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.mileage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.setPersonal (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.hits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.addFilters (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.TeamStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.TeamStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.AvatarInfo - **INHERITS** -> gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.avatarKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.AvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.suffixBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.totalDamaged (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.prevAccRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.avatarDamaged (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.accRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.avatarDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.AvatarInfo.getFullBadgeInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.AvatarInfo.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.vehicles - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.vehicles.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.achievements (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.playerRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.kills (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.fortResource (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.rank (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.statValues (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.realKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.intCD (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.playerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.xpSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicles (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.rankIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.player (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.squadIndex (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPersonal (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.tkills (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.respawns (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.timesDestroyed (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.setPersonal (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.teamSpecificStat (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_METHOD** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.addFilters (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.piercingHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.directHits (Runtime property descriptor)