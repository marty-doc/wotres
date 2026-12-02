# gui.battle_results.pbs_helpers.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.pbs_helpers.common
- **Objects:** 85
- **Updated:** 2026-12-02 11:04:32

## Objects

### gui.battle_results.pbs_helpers.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/pbs_helpers/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "BATTLE_RESULTS", 
    "FINISH_REASON", 
    "IBattleResultsService", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_RECORD", 
    "MARK_ON_GUN", 
    "MARK_ON_GUN_RECORD", 
    "PostbattleAchievementModel", 
    "R", 
    "SystemMessages", 
    "TOOLTIPS_CONSTANTS", 
    "_AchievementData", 
    "_PlayerNames", 
    "backport", 
    "chain", 
    "dependency", 
    "getAchievementCustomData", 
    "getAchievementTooltipArgs", 
    "getAchievementTooltipType", 
    "getArenaNameStr", 
    "getBattleResults", 
    "getEnemies", 
    "getPersonalAchievements", 
    "getRegularFinishResultResource", 
    "getTeamPlayerAchievements", 
    "getUserNames", 
    "getVehicleLevel", 
    "isPersonalBattleResult", 
    "isRealNameVisible", 
    "json", 
    "namedtuple", 
    "prepareAchievementData", 
    "pushNoBattleResultsDataMessage", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.ACHIEVEMENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLASS", 
    "CUSTOM", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getDetailsCalculation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.BATTLE_RESULTS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getDetailsTimeLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.BATTLE_RESULTS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getTeamStatsInfotipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.BATTLE_RESULTS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.BATTLE_RESULTS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getTeamStatsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.BATTLE_RESULTS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getVehicleDeadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, intType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.BATTLE_RESULTS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.common.FINISH_REASON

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

### gui.battle_results.pbs_helpers.common.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.common.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.pbs_helpers.common.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.pbs_helpers.common.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.MARK_OF_MASTERY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

markOfMastery

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.MARK_ON_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

marksOnGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACHIEVEMENT_LEFT_BLOCK", 
    "ACHIEVEMENT_RIGHT_BLOCK", 
    "MARK_OF_MASTERY", 
    "MARK_ON_GUN", 
    "_initialize", 
    "getGroupID", 
    "getIconName", 
    "getIsEpic", 
    "getName", 
    "getTooltipArgs", 
    "getTooltipId", 
    "setGroupID", 
    "setIconName", 
    "setIsEpic", 
    "setName", 
    "setTooltipArgs", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getIsEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setIsEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.pbs_helpers.common.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._AchievementData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AchievementData(name, isEpic, iconName, groupID, tooltipType, tooltipArgs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groupID", 
    "iconName", 
    "isEpic", 
    "name", 
    "tooltipArgs", 
    "tooltipType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AchievementData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AchievementData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData.isEpic

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData.tooltipArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._AchievementData.tooltipType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._AchievementData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common._PlayerNames

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PlayerNames(displayedName, hiddenName, isFakeNameVisible)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "displayedName", 
    "hiddenName", 
    "isFakeNameVisible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._PlayerNames._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common._PlayerNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._PlayerNames._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PlayerNames object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common._PlayerNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._PlayerNames._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PlayerNames object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common._PlayerNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._PlayerNames.displayedName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._PlayerNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._PlayerNames.hiddenName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._PlayerNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common._PlayerNames.isFakeNameVisible

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.common._PlayerNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.common.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.getAchievementCustomData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.getAchievementTooltipArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.getAchievementTooltipType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.getArenaNameStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.getEnemies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.getPersonalAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.getRegularFinishResultResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.pbs_helpers.common.getTeamPlayerAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.getUserNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (playerInfo, isPlayerRealNameVisible)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.getVehicleLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.common.isPersonalBattleResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, battleResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.isRealNameVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, playerInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.common.prepareAchievementData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, groupID, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.common.pushNoBattleResultsDataMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common.chain - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.chain.from_iterable (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.chain - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.chain.next (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._PlayerNames - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common._PlayerNames - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common._PlayerNames._make (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._PlayerNames - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._PlayerNames.displayedName (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._PlayerNames - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._PlayerNames.hiddenName (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._PlayerNames - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common._PlayerNames._replace (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._PlayerNames - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common._PlayerNames._asdict (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._PlayerNames - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._PlayerNames.isFakeNameVisible (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.common - **IMPORTS** -> json (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.common._AchievementData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common._AchievementData._make (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common._AchievementData._replace (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common._AchievementData._asdict (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._AchievementData.tooltipArgs (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._AchievementData.name (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._AchievementData.iconName (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._AchievementData.tooltipType (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._AchievementData.isEpic (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common._AchievementData - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.common._AchievementData.groupID (Runtime property descriptor)
- gui.battle_results.pbs_helpers.common - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setTooltipArgs (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setIconName (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setName (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getTooltipId (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setGroupID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getIconName (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getName (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getTooltipArgs (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getIsEpic (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.getGroupID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setTooltipId (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel._initialize (Runtime class dictionary)
- gui.battle_results.pbs_helpers.common.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.common.PostbattleAchievementModel.setIsEpic (Runtime class dictionary)